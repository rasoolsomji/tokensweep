# Tripura 2016

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Source:"
    C  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_External_Tripura_2016_Costing_Model.xlsx","Deworm the World External Tripura 2016 Costing Model")   <- as written in C1
        values: C=Deworm the World External Tripura 2016 C…
[3] A="Tripura August 2016 Cost per Child Analysis"
[4] A="May 2016-October 2016"
[6] C="I. Results"
[7] C="Cost per Child"
[8] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[9] C="DtWI"
    D  =E23   <- as written in D9  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=131238.5237
    E,G  =D9/$D$39   <- as written in E9  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1432644262, G=9.455452128
    F  =E34   <- as written in F9  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=8661742.565
[10] C="Government"
    D  =D23   <- as written in D10  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=156806.1552
    E,G  =D10/$D$39   <- as written in E10  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1711749203, G=11.29754474
    F  =D34   <- as written in F10  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=10349206.24
[11] C="Total"
    D:G  =SUM(D9:D10)   <- as written in D11  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=288044.6789, E=0.3144393465, F=19010948.81, G=20.75299687
[14] C="Cost by Program Area (USD)"
[15] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[16] C="Policy & Advocacy"
    D  =SUMIFS($N$47:$N$58, $P$47:$P$58, "Gov")   <- as written in D16  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=924.2424242
    E  =SUMIFS($N$47:$N$58, $P$47:$P$58, "DtWI")   <- as written in E16  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=4586.668657
    F  =SUM(D16:E16)   <- as written in F16  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=5510.911081
    G  =F16/$F$23   <- as written in G16  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.01913213986
[17] C="Prevalence Surveys"
    D  =SUMIFS($N$60:$N$66, $P$60:$P$66, "Gov")   <- as written in D17  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=0
    E  =SUMIFS($N$60:$N$66, $P$60:$P$66, "DtWI")   <- as written in E17  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=9377.21422
    F  =SUM(D17:E17)   <- as written in F17  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=9377.21422
    G  =F17/$F$23   <- as written in G17  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.03255472122
[18] C="Drug Procurement and Management"
    D  =SUMIFS($N$68, $P$68, "Gov")   <- as written in D18  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=37286.45818
    E  =SUMIFS($N$68, $P$68, "DtWI")   <- as written in E18  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=0
    F  =SUM(D18:E18)   <- as written in F18  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=37286.45818
    G  =F18/$F$23   <- as written in G18  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.129446787
[19] C="Training and Distribution"
    D  =SUMIFS($N$70:$N$79, $P$70:$P$79, "Gov")   <- as written in D19  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=53112.4697
    E  =SUMIFS($N$70:$N$79, $P$70:$P$79, "DtWI")   <- as written in E19  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=1297.495361
    F  =SUM(D19:E19)   <- as written in F19  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=54409.96506
    G  =F19/$F$23   <- as written in G19  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.1888941857
[20] C="Public Mobilization and Community Sensitization"
    D  =SUMIFS($N$81:$N$99, $P$81:$P$99, "Gov")   <- as written in D20  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=60958.71212
    E  =SUMIFS($N$81:$N$99, $P$81:$P$99, "DtWI")   <- as written in E20  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=4482.361634
    F  =SUM(D20:E20)   <- as written in F20  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=65441.07376
    G  =F20/$F$23   <- as written in G20  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.2271907053
[21] C="Monitoring and Evaluation"
    D  =SUMIFS($N$101:$N$115, $P$101:$P$115, "Gov")   <- as written in D21  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=4524.272727
    E  =SUMIFS($N$101:$N$115, $P$101:$P$115, "DtWI")   <- as written in E21  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=44790.69114
    F  =SUM(D21:E21)   <- as written in F21  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=49314.96387
    G  =F21/$F$23   <- as written in G21  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.1712059534
[22] C="Program Management and Planning"
    D  =SUMIFS($N$117:$N$152, $P$117:$P$152, "Gov")   <- as written in D22  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=0
    E  =SUMIFS($N$117:$N$152, $P$117:$P$152, "DtWI")   <- as written in E22  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=66704.09271
    F  =SUM(D22:E22)   <- as written in F22  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=66704.09271
    G  =F22/$F$23   <- as written in G22  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.2315755075
[23] C="Total"
    D:F  =SUM(D16:D22)   <- as written in D23  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=156806.1552, E=131238.5237, F=288044.6789
    G  =F23/$F$23   <- as written in G23  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[25] C="Cost by Program Area (local currency)"
[26] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[27] C="Policy & Advocacy"
    D  =SUMIFS($O$47:$O$58, $P$47:$P$58, "Gov")   <- as written in D27  (pattern 1 of 4 in this row)  fmt [$INR]\ #,##0
        values: D=61000
    E  =SUMIFS($O$47:$O$58, $P$47:$P$58, "DtWI")   <- as written in E27  (pattern 2 of 4 in this row)  fmt [$INR]\ #,##0
        values: E=302720.1314
    F  =SUM(D27:E27)   <- as written in F27  (pattern 3 of 4 in this row)  fmt [$INR]\ #,##0
        values: F=363720.1314
    G  =F27/$F$34   <- as written in G27  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.01913213986
[28] C="Prevalence Surveys"
    D  =SUMIFS($O$60:$O$66, $P$60:$P$66, "Gov")   <- as written in D28  (pattern 1 of 4 in this row)  fmt [$INR]\ #,##0
        values: D=0
    E  =SUMIFS($O$60:$O$66, $P$60:$P$66, "DtWI")   <- as written in E28  (pattern 2 of 4 in this row)  fmt [$INR]\ #,##0
        values: E=618896.1385
    F  =SUM(D28:E28)   <- as written in F28  (pattern 3 of 4 in this row)  fmt [$INR]\ #,##0
        values: F=618896.1385
    G  =F28/$F$34   <- as written in G28  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.03255472122
[29] C="Drug Procurement and Management"
    D  =SUMIFS($O$68, $P$68, "Gov")   <- as written in D29  (pattern 1 of 4 in this row)  fmt [$INR]\ #,##0
        values: D=2460906.24
    E  =SUMIFS($O$68, $P$68, "DtWI")   <- as written in E29  (pattern 2 of 4 in this row)  fmt [$INR]\ #,##0
        values: E=0
    F  =SUM(D29:E29)   <- as written in F29  (pattern 3 of 4 in this row)  fmt [$INR]\ #,##0
        values: F=2460906.24
    G  =F29/$F$34   <- as written in G29  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.129446787
[30] C="Training and Distribution"
    D  =SUMIFS($O$70:$O$79, $P$70:$P$79, "Gov")   <- as written in D30  (pattern 1 of 4 in this row)  fmt [$INR]\ #,##0
        values: D=3505423
    E  =SUMIFS($O$70:$O$79, $P$70:$P$79, "DtWI")   <- as written in E30  (pattern 2 of 4 in this row)  fmt [$INR]\ #,##0
        values: E=85634.69385
    F  =SUM(D30:E30)   <- as written in F30  (pattern 3 of 4 in this row)  fmt [$INR]\ #,##0
        values: F=3591057.694
    G  =F30/$F$34   <- as written in G30  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.1888941857
[31] C="Public Mobilization and Community Sensitization"
    D  =SUMIFS($O$81:$O$99, $P$81:$P$99, "Gov")   <- as written in D31  (pattern 1 of 4 in this row)  fmt [$INR]\ #,##0
        values: D=4023275
    E  =SUMIFS($O$81:$O$99, $P$81:$P$99, "DtWI")   <- as written in E31  (pattern 2 of 4 in this row)  fmt [$INR]\ #,##0
        values: E=295835.8678
    F  =SUM(D31:E31)   <- as written in F31  (pattern 3 of 4 in this row)  fmt [$INR]\ #,##0
        values: F=4319110.868
    G  =F31/$F$34   <- as written in G31  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.2271907053
[32] C="Monitoring and Evaluation"
    D  =SUMIFS($O$101:$O$115, $P$101:$P$115, "Gov")   <- as written in D32  (pattern 1 of 4 in this row)  fmt [$INR]\ #,##0
        values: D=298602
    E  =SUMIFS($O$101:$O$115, $P$101:$P$115, "DtWI")   <- as written in E32  (pattern 2 of 4 in this row)  fmt [$INR]\ #,##0
        values: E=2956185.615
    F  =SUM(D32:E32)   <- as written in F32  (pattern 3 of 4 in this row)  fmt [$INR]\ #,##0
        values: F=3254787.615
    G  =F32/$F$34   <- as written in G32  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.1712059534
[33] C="Program Management and Planning"
    D  =SUMIFS($O$117:$O$152, $P$117:$P$152, "Gov")   <- as written in D33  (pattern 1 of 4 in this row)  fmt [$INR]\ #,##0
        values: D=0
    E  =SUMIFS($O$117:$O$152, $P$117:$P$152, "DtWI")   <- as written in E33  (pattern 2 of 4 in this row)  fmt [$INR]\ #,##0
        values: E=4402470.119
    F  =SUM(D33:E33)   <- as written in F33  (pattern 3 of 4 in this row)  fmt [$INR]\ #,##0
        values: F=4402470.119
    G  =F33/$F$34   <- as written in G33  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.2315755075
[34] C="Total"
    D:F  =SUM(D27:D33)   <- as written in D34  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=10349206.24, E=8661742.565, F=19010948.81
    G  =F34/$F$34   <- as written in G34  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[38] C="II. Assumptions"
[39] C="Approximate # children treated"
    D  entered values: D=916058  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[40] C="Exchange rate"
    D  entered values: D=66
[44] C="III. Calculations"
[45] B="Cost Type" | C="Cost Category" | D="Detail" | E="Direct/Imputed" | F="# Units" | G="Unit type" | H="# Units" | I="Unit type" | J="Unit cost, local currency" | K="Unit cost, USD" | L="Partner Spending, INR" | M="Evidence Action Spending, USD" | N="Total cost, USD" | O="Total cost, local currency" | P="Expensing Party"
[46] B="Policy & Advocacy"
[47] B="Office Expenses" | C="Telephone" | E="Direct" | P="DtWI"
    M  entered values: M=3.06952  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L47/$D$40)+M47   <- as written in N47  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=3.06952
    O  =N47*$D$40   <- as written in O47  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=202.58832
[48] B="Implementation" | C="State Steering Committee Meeting (GoI)" | E="Direct" | P="Gov"
    L  entered values: L=61000  fmt [$INR]\ #,##0
    M  entered values: M=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L48/$D$40)+M48   <- as written in N48  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=924.2424242
    O  =N48*$D$40   <- as written in O48  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=61000
[49] C="Meeting Venue & Refreshment" | E="Direct" | P="DtWI"
    M  entered values: M=141.98528  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L49/$D$40)+M49   <- as written in N49  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=141.98528
    O  =N49*$D$40   <- as written in O49  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=9371.02848
[50] C="Printing and Reproduction" | E="Direct" | P="DtWI"
    M  entered values: M=0.06808  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    N  =(L50/$D$40)+M50   <- as written in N50  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: N=0.06808
    O  =N50*$D$40   <- as written in O50  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=4.49328
[51] B="Travel" | C="Domestic Flights" | E="Direct" | P="DtWI"
    M  entered values: M=2618.56462  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L51/$D$40)+M51   <- as written in N51  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=2618.56462
    O  =N51*$D$40   <- as written in O51  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=172825.2649
[52] C="Ground Transportation" | E="Direct" | P="DtWI"
    M  entered values: M=244.71466  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L52/$D$40)+M52   <- as written in N52  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=244.71466
    O  =N52*$D$40   <- as written in O52  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=16151.16756
[53] C="Lodging" | E="Direct" | P="DtWI"
    M  entered values: M=517.7209  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L53/$D$40)+M53   <- as written in N53  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=517.7209
    O  =N53*$D$40   <- as written in O53  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=34169.5794
[54] C="Meals" | E="Direct" | P="DtWI"
    M  entered values: M=9.671975  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L54/$D$40)+M54   <- as written in N54  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=9.671975
    O  =N54*$D$40   <- as written in O54  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=638.35035
[55] C="Per Diem" | E="Direct" | P="DtWI"
    M  entered values: M=265.69848  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L55/$D$40)+M55   <- as written in N55  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=265.69848
    O  =N55*$D$40   <- as written in O55  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=17536.09968
[56] B="Other" | C="Overhead" | E="Imputed" | P="DtWI"
    M  entered values: M=15.29506575  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L56/$D$40)+M56   <- as written in N56  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=15.29506575
    O  =N56*$D$40   <- as written in O56  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=1009.47434
[57] C="Subcontract Fee" | E="Imputed" | P="DtWI"
    M  entered values: M=213.4001246  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L57/$D$40)+M57   <- as written in N57  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=213.4001246
    O  =N57*$D$40   <- as written in O57  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=14084.40822
[58] C="Service Tax" | E="Imputed" | P="DtWI"
    M  entered values: M=556.4799519  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L58/$D$40)+M58   <- as written in N58  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=556.4799519
    O  =N58*$D$40   <- as written in O58  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=36727.67683
[59] B="Prevalence Surveys"
[60] B="Implementation" | C="Implementation Costs (Amortized)" | D="Prevalence and intensity surveys for STH (estimate)" | E="Imputed" | P="DtWI"
    M  entered values: M=9189.844  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L60/$D$40)+M60   <- as written in N60  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=9189.844
    O  =N60*$D$40   <- as written in O60  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=606529.704
[61] B="Travel" | C="Domestic Flights" | E="Direct" | P="DtWI"
    M  entered values: M=55.9366  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L61/$D$40)+M61   <- as written in N61  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=55.9366
    O  =N61*$D$40   <- as written in O61  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=3691.8156
[62] C="Ground Transportation" | E="Direct" | P="DtWI"
    M  entered values: M=41.1662  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L62/$D$40)+M62   <- as written in N62  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=41.1662
    O  =N62*$D$40   <- as written in O62  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=2716.9692
[63] C="Lodging" | E="Direct" | P="DtWI"
    M  entered values: M=52.5659  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L63/$D$40)+M63   <- as written in N63  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=52.5659
    O  =N63*$D$40   <- as written in O63  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=3469.3494
[64] C="Meals" | E="Direct" | P="DtWI"
    M  entered values: M=0.3256  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L64/$D$40)+M64   <- as written in N64  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=0.3256
    O  =N64*$D$40   <- as written in O64  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=21.4896
[65] C="Per Diem" | E="Direct" | P="DtWI"
    M  entered values: M=37.3145  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L65/$D$40)+M65   <- as written in N65  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=37.3145
    O  =N65*$D$40   <- as written in O65  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=2462.757
[66] B="Other" | C="Printing and Reproduction" | E="Direct" | P="DtWI"
    M  entered values: M=0.06142  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L66/$D$40)+M66   <- as written in N66  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=0.06142
    O  =N66*$D$40   <- as written in O66  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=4.05372
[67] B="Drug Procurement and Management"
[68] B="Implementation" | C="Purchase/donation of Tablets" | E="Imputed" | G="tablets" | P="Gov"
    F  entered values: F=1183128  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    K  entered values: K=2.08  fmt [$INR]\ #,##0.00
    L  entered values: L=2460906.24  fmt [$INR]\ #,##0
    M  entered values: M=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L68/$D$40)+M68   <- as written in N68  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=37286.45818
    O  =N68*$D$40   <- as written in O68  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=2460906.24
    H:J  EMPTY (no value, no formula)
[69] B="Training and Distribution"
[70] B="Implementation" | C="SMS Costs" | E="Direct" | P="DtWI"
    M  entered values: M=1050.8  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L70/$D$40)+M70   <- as written in N70  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=1050.8
    O  =N70*$D$40   <- as written in O70  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=69352.8
[71] C="District Level Training (GoI)" | E="Direct" | P="Gov"
    L  entered values: L=25728  fmt [$INR]\ #,##0
    M  entered values: M=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L71/$D$40)+M71   <- as written in N71  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=389.8181818
    O  =N71*$D$40   <- as written in O71  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=25728
[72] C="State Level Training (GoI)" | E="Direct" | P="Gov"
    L  entered values: L=382000  fmt [$INR]\ #,##0
    M  entered values: M=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L72/$D$40)+M72   <- as written in N72  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=5787.878788
    O  =N72*$D$40   <- as written in O72  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=382000
[73] C="Cluster & PHC Level Training (GoI)" | E="Direct" | P="Gov"
    L  entered values: L=3097695  fmt [$INR]\ #,##0
    M  entered values: M=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L73/$D$40)+M73   <- as written in N73  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=46934.77273
    O  =N73*$D$40   <- as written in O73  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=3097695
[74] C="Consultant Fees" | E="Direct" | P="DtWI"
    M  entered values: M=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L74/$D$40)+M74   <- as written in N74  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=0
    O  =N74*$D$40   <- as written in O74  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=0
[75] B="Travel" | C="Ground Transportation" | E="Direct" | P="DtWI"
    M  entered values: M=3.38032  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L75/$D$40)+M75   <- as written in N75  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=3.38032
    O  =N75*$D$40   <- as written in O75  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=223.10112
[76] C="Lodging" | E="Direct" | P="DtWI"
    M  entered values: M=10.36  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L76/$D$40)+M76   <- as written in N76  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=10.36
    O  =N76*$D$40   <- as written in O76  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=683.76
[77] C="Per Diem" | E="Direct" | P="DtWI"
    M  entered values: M=9.99  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L77/$D$40)+M77   <- as written in N77  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=9.99
    O  =N77*$D$40   <- as written in O77  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=659.34
[78] B="Other" | C="Subcontract Fee" | E="Imputed" | P="DtWI"
    M  entered values: M=61.7854934  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L78/$D$40)+M78   <- as written in N78  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=61.7854934
    O  =N78*$D$40   <- as written in O78  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=4077.842564
[79] C="Service Tax" | E="Imputed" | P="DtWI"
    M  entered values: M=161.179548  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L79/$D$40)+M79   <- as written in N79  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=161.179548
    O  =N79*$D$40   <- as written in O79  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=10637.85017
[80] B="Public Mobilization and Community Sensitization"
[81] B="Implementation" | C="ASHA (Accredited Social Health Activist) Incentives (GoI)" | E="Direct" | P="Gov"
    L  entered values: L=616900  fmt [$INR]\ #,##0
    M  entered values: M=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L81/$D$40)+M81   <- as written in N81  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=9346.969697
    O  =N81*$D$40   <- as written in O81  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=616900
[82] C="Media Activities (GoI)" | E="Direct" | P="Gov"
    L  entered values: L=1527775  fmt [$INR]\ #,##0
    M  entered values: M=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L82/$D$40)+M82   <- as written in N82  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=23148.10606
    O  =N82*$D$40   <- as written in O82  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=1527775
[83] C="Printing: Awareness Materials (GoI)" | E="Direct" | P="Gov"
    L  entered values: L=1878600  fmt [$INR]\ #,##0
    M  entered values: M=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L83/$D$40)+M83   <- as written in N83  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=28463.63636
    O  =N83*$D$40   <- as written in O83  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=1878600
[84] C="Launch Events: venue, sound systems, refreshments" | E="Direct" | P="DtWI"
    M  entered values: M=187.2459  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L84/$D$40)+M84   <- as written in N84  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=187.2459
    O  =N84*$D$40   <- as written in O84  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=12358.2294
[85] C="Promotional Costs: Video and Photographs of Deworming Day" | E="Direct" | P="DtWI"
    M  entered values: M=669.28264  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L85/$D$40)+M85   <- as written in N85  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=669.28264
    O  =N85*$D$40   <- as written in O85  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=44172.65424
[86] C="Promotional Items" | E="Direct" | P="DtWI"
    M  entered values: M=171.83022  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L86/$D$40)+M86   <- as written in N86  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=171.83022
    O  =N86*$D$40   <- as written in O86  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=11340.79452
[87] C="Meeting Venue & Refreshment" | E="Direct" | P="DtWI"
    M  entered values: M=0.0444  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L87/$D$40)+M87   <- as written in N87  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=0.0444
    O  =N87*$D$40   <- as written in O87  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=2.9304
[88] C="Market Research - communication material design" | E="Direct" | P="DtWI"
    M  entered values: M=1067.0726  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L88/$D$40)+M88   <- as written in N88  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=1067.0726
    O  =N88*$D$40   <- as written in O88  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=70426.7916
[89] C="Material Design" | E="Direct" | P="DtWI"
    M  entered values: M=44.4  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L89/$D$40)+M89   <- as written in N89  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=44.4
    O  =N89*$D$40   <- as written in O89  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=2930.4
[90] C="Printing and Reproduction" | E="Direct" | P="DtWI"
    M  entered values: M=694.63086  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L90/$D$40)+M90   <- as written in N90  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=694.63086
    O  =N90*$D$40   <- as written in O90  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=45845.63676
[91] C="Public Relations" | E="Direct" | P="DtWI"
    M  entered values: M=573.5  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L91/$D$40)+M91   <- as written in N91  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=573.5
    O  =N91*$D$40   <- as written in O91  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=37851
[92] B="Travel" | C="Domestic Flights" | E="Direct" | P="DtWI"
    M  entered values: M=124.07358  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L92/$D$40)+M92   <- as written in N92  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=124.07358
    O  =N92*$D$40   <- as written in O92  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=8188.85628
[93] C="Ground Transportation" | E="Direct" | P="DtWI"
    M  entered values: M=43.30036  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L93/$D$40)+M93   <- as written in N93  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=43.30036
    O  =N93*$D$40   <- as written in O93  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=2857.82376
[94] C="Lodging" | E="Direct" | P="DtWI"
    M  entered values: M=87.85354  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L94/$D$40)+M94   <- as written in N94  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=87.85354
    O  =N94*$D$40   <- as written in O94  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=5798.33364
[95] C="Meals" | E="Direct" | P="DtWI"
    M  entered values: M=29.72358  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L95/$D$40)+M95   <- as written in N95  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=29.72358
    O  =N95*$D$40   <- as written in O95  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=1961.75628
[96] C="Per Diem" | E="Direct" | P="DtWI"
    M  entered values: M=27.24976  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L96/$D$40)+M96   <- as written in N96  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=27.24976
    O  =N96*$D$40   <- as written in O96  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=1798.48416
[97] B="Other" | C="Overhead" | E="Imputed" | P="DtWI"
    M  entered values: M=44.2  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L97/$D$40)+M97   <- as written in N97  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=44.2
    O  =N97*$D$40   <- as written in O97  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=2917.2
[98] C="Subcontract Fee" | E="Imputed" | P="DtWI"
    M  entered values: M=198.9600778  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L98/$D$40)+M98   <- as written in N98  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=198.9600778
    O  =N98*$D$40   <- as written in O98  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=13131.36513
[99] C="Service Tax" | E="Imputed" | P="DtWI"
    M  entered values: M=518.994116  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L99/$D$40)+M99   <- as written in N99  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=518.994116
    O  =N99*$D$40   <- as written in O99  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=34253.61166
[100] B="Monitoring and Evaluation"
[101] B="Office Expenses" | C="Telephone" | E="Direct" | P="DtWI"
    M  entered values: M=5.69578  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L101/$D$40)+M101   <- as written in N101  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=5.69578
    O  =N101*$D$40   <- as written in O101  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=375.92148
[102] B="Implementation" | C="Data Quality Assurance" | E="Direct" | P="DtWI"
    M  entered values: M=6543.08  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L102/$D$40)+M102   <- as written in N102  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=6543.08
    O  =N102*$D$40   <- as written in O102  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=431843.28
[103] C="Meeting Venue & Refreshment" | E="Direct" | P="DtWI"
    M  entered values: M=79.92  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L103/$D$40)+M103   <- as written in N103  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=79.92
    O  =N103*$D$40   <- as written in O103  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=5274.72
[104] C="Independent Monitoring Agency" | E="Direct" | P="DtWI"
    M  entered values: M=34879.234  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L104/$D$40)+M104   <- as written in N104  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=34879.234
    O  =N104*$D$40   <- as written in O104  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=2302029.444
[105] C="Monitoring Support State Level" | E="Direct" | P="Gov"
    L  entered values: L=30030  fmt [$INR]\ #,##0
    M  entered values: M=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L105/$D$40)+M105   <- as written in N105  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=455
    O  =N105*$D$40   <- as written in O105  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=30030
[106] C="Monitoring Support District & Block Level" | E="Direct" | P="Gov"
    L  entered values: L=268572  fmt [$INR]\ #,##0
    M  entered values: M=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L106/$D$40)+M106   <- as written in N106  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=4069.272727
    O  =N106*$D$40   <- as written in O106  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=268572
[107] C="NDD APP Development" | E="Direct" | P="DtWI"
    M  entered values: M=678.57852  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L107/$D$40)+M107   <- as written in N107  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=678.57852
    O  =N107*$D$40   <- as written in O107  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=44786.18232
[108] C="Printing and Reproduction" | E="Direct" | P="DtWI"
    M  entered values: M=0.3404  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L108/$D$40)+M108   <- as written in N108  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=0.3404
    O  =N108*$D$40   <- as written in O108  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=22.4664
[109] C="Telecallers: salaries" | E="Direct" | P="DtWI"
    M  entered values: M=1017.5  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L109/$D$40)+M109   <- as written in N109  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=1017.5
    O  =N109*$D$40   <- as written in O109  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=67155
[110] C="Material Design" | E="Direct" | P="DtWI"
    M  entered values: M=63.57266  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L110/$D$40)+M110   <- as written in N110  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=63.57266
    O  =N110*$D$40   <- as written in O110  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=4195.79556
[111] B="Travel" | C="Domestic Flights" | E="Direct" | P="DtWI"
    M  entered values: M=271.4283  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L111/$D$40)+M111   <- as written in N111  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=271.4283
    O  =N111*$D$40   <- as written in O111  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=17914.2678
[112] C="Ground Transportation" | E="Direct" | P="DtWI"
    M  entered values: M=38.36308  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L112/$D$40)+M112   <- as written in N112  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=38.36308
    O  =N112*$D$40   <- as written in O112  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=2531.96328
[113] C="Lodging" | E="Direct" | P="DtWI"
    M  entered values: M=719.1024  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L113/$D$40)+M113   <- as written in N113  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=719.1024
    O  =N113*$D$40   <- as written in O113  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=47460.7584
[114] C="Per Diem" | E="Direct" | P="DtWI"
    M  entered values: M=477.596  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L114/$D$40)+M114   <- as written in N114  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=477.596
    O  =N114*$D$40   <- as written in O114  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=31521.336
[115] C="Meals" | E="Direct" | P="DtWI"
    M  entered values: M=16.28  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L115/$D$40)+M115   <- as written in N115  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=16.28
    O  =N115*$D$40   <- as written in O115  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=1074.48
[116] B="Program Management and Planning"
[117] B="Occupancy" | C="Office Rent" | E="Direct" | P="DtWI"
    M  entered values: M=2128.85858  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L117/$D$40)+M117   <- as written in N117  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=2128.85858
    O  =N117*$D$40   <- as written in O117  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=140504.6663
[118] C="Office Equipment Purchase & Rental" | E="Direct" | P="DtWI"
    M  entered values: M=972.77958  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L118/$D$40)+M118   <- as written in N118  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=972.77958
    O  =N118*$D$40   <- as written in O118  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=64203.45228
[119] C="Office Maintenance, Cleaning and Repairs" | E="Direct" | P="DtWI"
    M  entered values: M=537.84902  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L119/$D$40)+M119   <- as written in N119  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=537.84902
    O  =N119*$D$40   <- as written in O119  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=35498.03532
[120] C="Utilities: water and electricity" | E="Direct" | P="DtWI"
    M  entered values: M=243.9558  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L120/$D$40)+M120   <- as written in N120  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=243.9558
    O  =N120*$D$40   <- as written in O120  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=16101.0828
[121] B="Office Expenses" | C="Office Consumables (stationery, ink, water, etc)" | E="Direct" | P="DtWI"
    M  entered values: M=424.13892  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L121/$D$40)+M121   <- as written in N121  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=424.13892
    O  =N121*$D$40   <- as written in O121  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=27993.16872
[122] C="Courier Costs" | E="Direct" | P="DtWI"
    M  entered values: M=82.467155  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L122/$D$40)+M122   <- as written in N122  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=82.467155
    O  =N122*$D$40   <- as written in O122  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=5442.83223
[123] C="Computer Purchase and Maintenance" | E="Direct" | P="DtWI"
    M  entered values: M=1899.368865  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L123/$D$40)+M123   <- as written in N123  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=1899.368865
    O  =N123*$D$40   <- as written in O123  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=125358.3451
[124] C="Telephone" | E="Direct" | P="DtWI"
    M  entered values: M=272.564305  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L124/$D$40)+M124   <- as written in N124  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=272.564305
    O  =N124*$D$40   <- as written in O124  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=17989.24413
[125] C="Software Licenses and Fees" | E="Direct" | P="DtWI"
    M  entered values: M=426.8357  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L125/$D$40)+M125   <- as written in N125  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=426.8357
    O  =N125*$D$40   <- as written in O125  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=28171.1562
[126] C="Network/Internet" | E="Direct" | P="DtWI"
    M  entered values: M=332.36342  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L126/$D$40)+M126   <- as written in N126  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=332.36342
    O  =N126*$D$40   <- as written in O126  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=21935.98572
[127] B="Implementation" | C="Printing and Reproduction" | E="Direct" | P="DtWI"
    M  entered values: M=480.914125  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L127/$D$40)+M127   <- as written in N127  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=480.914125
    O  =N127*$D$40   <- as written in O127  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=31740.33225
[128] C="Professional Development" | E="Direct" | P="DtWI"
    M  entered values: M=113.59  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L128/$D$40)+M128   <- as written in N128  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=113.59
    O  =N128*$D$40   <- as written in O128  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=7496.94
[129] C="Promotion & PR" | E="Direct" | P="DtWI"
    M  entered values: M=61.875  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L129/$D$40)+M129   <- as written in N129  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=61.875
    O  =N129*$D$40   <- as written in O129  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=4083.75
[130] C="Professional Fees" | E="Direct" | P="DtWI"
    M  entered values: M=116.546375  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L130/$D$40)+M130   <- as written in N130  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=116.546375
    O  =N130*$D$40   <- as written in O130  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=7692.06075
[131] C="Consultant Fees" | E="Direct" | P="DtWI"
    M  entered values: M=2634.375125  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L131/$D$40)+M131   <- as written in N131  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=2634.375125
    O  =N131*$D$40   <- as written in O131  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=173868.7583
[132] C="Meeting Venue & Refreshment" | E="Direct" | P="DtWI"
    M  entered values: M=2047.51858  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L132/$D$40)+M132   <- as written in N132  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=2047.51858
    O  =N132*$D$40   <- as written in O132  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=135136.2263
[133] B="Personnel" | C="Compensation - Non US" | E="Direct" | P="DtWI"
    M  entered values: M=26209.61212  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L133/$D$40)+M133   <- as written in N133  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=26209.61212
    O  =N133*$D$40   <- as written in O133  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=1729834.4
[134] C="Compensation - US" | E="Direct" | P="DtWI"
    M  entered values: M=6684.4382  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L134/$D$40)+M134   <- as written in N134  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=6684.4382
    O  =N134*$D$40   <- as written in O134  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=441172.9212
[135] C="Payroll Tax US" | E="Direct" | P="DtWI"
    M  entered values: M=504.898075  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L135/$D$40)+M135   <- as written in N135  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=504.898075
    O  =N135*$D$40   <- as written in O135  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=33323.27295
[136] C="Recruiting expenses" | E="Direct" | P="DtWI"
    M  entered values: M=239.7748  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L136/$D$40)+M136   <- as written in N136  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=239.7748
    O  =N136*$D$40   <- as written in O136  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=15825.1368
[137] C="Employee Benefits" | E="Direct" | P="DtWI"
    M  entered values: M=579.96015  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L137/$D$40)+M137   <- as written in N137  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=579.96015
    O  =N137*$D$40   <- as written in O137  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=38277.3699
[138] C="Employee Insurance" | E="Direct" | P="DtWI"
    M  entered values: M=500.672525  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L138/$D$40)+M138   <- as written in N138  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=500.672525
    O  =N138*$D$40   <- as written in O138  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=33044.38665
[139] B="Travel" | C="Domestic Flights" | E="Direct" | P="DtWI"
    M  entered values: M=2069.984535  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L139/$D$40)+M139   <- as written in N139  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=2069.984535
    O  =N139*$D$40   <- as written in O139  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=136618.9793
[140] C="International Flights" | E="Direct" | P="DtWI"
    M  entered values: M=335.755125  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L140/$D$40)+M140   <- as written in N140  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=335.755125
    O  =N140*$D$40   <- as written in O140  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=22159.83825
[141] C="Ground Transportation" | E="Direct" | P="DtWI"
    M  entered values: M=1195.465518  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L141/$D$40)+M141   <- as written in N141  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=1195.465518
    O  =N141*$D$40   <- as written in O141  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=78900.72421
[142] C="Lodging" | E="Direct" | P="DtWI"
    M  entered values: M=2137.95607  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L142/$D$40)+M142   <- as written in N142  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=2137.95607
    O  =N142*$D$40   <- as written in O142  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=141105.1006
[143] C="Meals" | E="Direct" | P="DtWI"
    M  entered values: M=760.46261  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L143/$D$40)+M143   <- as written in N143  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=760.46261
    O  =N143*$D$40   <- as written in O143  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=50190.53226
[144] C="Per Diem" | E="Direct" | P="DtWI"
    M  entered values: M=1332.832019  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L144/$D$40)+M144   <- as written in N144  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=1332.832019
    O  =N144*$D$40   <- as written in O144  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=87966.91325
[145] C="Visas" | E="Direct" | P="DtWI"
    M  entered values: M=23.25  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L145/$D$40)+M145   <- as written in N145  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=23.25
    O  =N145*$D$40   <- as written in O145  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=1534.5
[146] C="Travel Insurance" | E="Direct" | P="DtWI"
    M  entered values: M=5.2345  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L146/$D$40)+M146   <- as written in N146  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=5.2345
    O  =N146*$D$40   <- as written in O146  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=345.477
[147] B="Other" | C="SB Tax" | E="Direct" | P="DtWI"
    M  entered values: M=246.17802  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L147/$D$40)+M147   <- as written in N147  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=246.17802
    O  =N147*$D$40   <- as written in O147  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=16247.74932
[148] C="Service Tax" | E="Direct" | P="DtWI"
    M  entered values: M=23.73328  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L148/$D$40)+M148   <- as written in N148  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=23.73328
    O  =N148*$D$40   <- as written in O148  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=1566.39648
[149] C="Bank Charges" | E="Direct" | P="DtWI"
    M  entered values: M=18.648783  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L149/$D$40)+M149   <- as written in N149  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=18.648783
    O  =N149*$D$40   <- as written in O149  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=1230.819678
[150] C="Overhead" | E="Imputed" | P="DtWI"
    M  entered values: M=2130.541443  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L150/$D$40)+M150   <- as written in N150  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=2130.541443
    O  =N150*$D$40   <- as written in O150  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=140615.7353
[151] C="Subcontract Fee" | E="Imputed" | P="DtWI"
    M  entered values: M=2478.146258  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L151/$D$40)+M151   <- as written in N151  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=2478.146258
    O  =N151*$D$40   <- as written in O151  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=163557.653
[152] C="Service Tax" | E="Imputed" | P="DtWI"
    M  entered values: M=6450.548124  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N  =(L152/$D$40)+M152   <- as written in N152  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=6450.548124
    O  =N152*$D$40   <- as written in O152  (pattern 2 of 2 in this row)  fmt _([$INR]\ * #,##0_);_([$INR]\ * \(#,##0\);_([$INR]\ * "-"??_);_(@_)
        values: O=425736.1762
[154] C="Totals"
    L  entered values: L=10349206.24  fmt [$INR]\ #,##0
    M  entered values: M=131238.5237  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    N:O  =SUM(N47:N152)   <- as written in N154  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=288044.6789, O=19010948.81
```
