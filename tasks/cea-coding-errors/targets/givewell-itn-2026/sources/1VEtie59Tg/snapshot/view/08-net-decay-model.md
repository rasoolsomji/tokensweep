# Net decay model

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Net decay model (separated from the "Effective coverage" sheet to preserve space)"
[3] B="For more information about how we model LLIN decay rates, see this page."
[5] B="Annual net decay function, DRC" | G="Annual net decay function, other countries"
[6] B="Midpoint of year following a distribution" | C="Projected effective coverage years per year" | G="Midpoint of year following a distribution" | H="Projected effective coverage years per year"
[7]
    B,G  entered values: B=0, G=0
    C,H  entered values: C=1, H=1  fmt 0.00
    D:F  EMPTY (no value, no formula)
[8]
    B,G  entered values: B=1, G=1
    C  ='Effective coverage'!J82   <- as written in C8  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=0.808649581
    H  ='Effective coverage'!I82   <- as written in H8  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=0.9152954086
    D:F  EMPTY (no value, no formula)
[9]
    B,G  entered values: B=2, G=2
    C  ='Effective coverage'!J83   <- as written in C9  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=0.6004596144
    H  ='Effective coverage'!I83   <- as written in H9  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=0.7156622757
    D:F  EMPTY (no value, no formula)
[10]
    B,G  entered values: B=3, G=3
    C  ='Effective coverage'!J84   <- as written in C10  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=0.3248545315
    H  ='Effective coverage'!I84   <- as written in H10  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=0.4810232518
    D:F  EMPTY (no value, no formula)
[11]
    B,G  entered values: B=4, G=4
    C  ='Effective coverage'!J85   <- as written in C11  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=0.07017694182
    H  ='Effective coverage'!I85   <- as written in H11  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=0.2032872753
    D:F  EMPTY (no value, no formula)
[12]
    B,G  entered values: B=5, G=5
    C  ='Effective coverage'!J86   <- as written in C12  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=0
    H  ='Effective coverage'!I86   <- as written in H12  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=0.06133062378
    D:F  EMPTY (no value, no formula)
[13]
    B,G  entered values: B=6, G=6
    C  ='Effective coverage'!J87   <- as written in C13  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=0
    H  ='Effective coverage'!I87   <- as written in H13  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=0.0102216156
    D:F  EMPTY (no value, no formula)
[15] B="Expanded net decay function, DRC" | G="Expanded net decay function, other countries"
[16] B="Months after distribution" | C="Projected effective coverage years" | D="Average coverage years per year based on cumulative interval" | E="Effective coverage years remaining at the end of the month" | G="Months after distribution" | H="Projected effective coverage years" | I="Average coverage years per year based on cumulative interval" | J="Effective coverage years remaining at the end of the month"
[17]
    B,G  entered values: B=0, G=0
    C,H  =C7   <- as written in C17  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=1, H=1
    D,I  =AVERAGE(C$17:C17)   <- as written in D17  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=1, I=1
    E,J  =SUM(C18:C89)/12   <- as written in E17  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=1.810311607, J=2.363774528
    F  EMPTY (no value, no formula)
[18]
    B,G  entered values: B=1, G=1
    C,H  =C17-((C17-C20)/3)   <- as written in C18  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.9681082635, H=0.9858825681
    D,I  =AVERAGE(C$17:C18)   <- as written in D18  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.9840541318, I=0.9929412841
    E,J  =SUM(C19:C90)/12   <- as written in E18  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=1.729635918, J=2.281617647
    F  EMPTY (no value, no formula)
[19]
    B,G  entered values: B=2, G=2
    C,H  =C18-((C17-C20)/3)   <- as written in C19  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.936216527, H=0.9717651362
    D,I  =AVERAGE(C$17:C19)   <- as written in D19  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.9681082635, I=0.9858825681
    E,J  =SUM(C20:C91)/12   <- as written in E19  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=1.651617874, J=2.200637219
    F  EMPTY (no value, no formula)
[20]
    B,G  entered values: B=3, G=3
    C,H  =average(C17,C23)   <- as written in C20  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.9043247905, H=0.9576477043
    D,I  =AVERAGE(C$17:C20)   <- as written in D20  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.9521623953, I=0.9788238522
    E,J  =SUM(C21:C92)/12   <- as written in E20  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=1.576257475, J=2.120833244
    F  EMPTY (no value, no formula)
[21]
    B,G  entered values: B=4, G=4
    C,H  =C20-((C20-C23)/3)   <- as written in C21  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.872433054, H=0.9435302724
    D,I  =AVERAGE(C$17:C21)   <- as written in D21  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.936216527, I=0.9717651362
    E,J  =SUM(C22:C93)/12   <- as written in E21  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=1.503554721, J=2.042205721
    F  EMPTY (no value, no formula)
[22]
    B,G  entered values: B=5, G=5
    C,H  =C21-((C20-C23)/3)   <- as written in C22  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.8405413175, H=0.9294128405
    D,I  =AVERAGE(C$17:C22)   <- as written in D22  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.9202706588, I=0.9647064203
    E,J  =SUM(C23:C94)/12   <- as written in E22  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=1.433509611, J=1.964754651
    F  EMPTY (no value, no formula)
[23]
    B,G  entered values: B=6, G=6
    C,H  =C8   <- as written in C23  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.808649581, H=0.9152954086
    D,I  =AVERAGE(C$17:C23)   <- as written in D23  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.9043247905, I=0.9576477043
    E,J  =SUM(C24:C95)/12   <- as written in E23  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=1.366122146, J=1.888480034
    F  EMPTY (no value, no formula)
[24]
    B,G  entered values: B=7, G=7
    C,H  =C23-((C23-C26)/3)   <- as written in C24  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.7913004172, H=0.8986593142
    D,I  =AVERAGE(C$17:C24)   <- as written in D24  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.8901967439, I=0.9502741556
    E,J  =SUM(C25:C96)/12   <- as written in E24  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=1.300180444, J=1.813591758
    F  EMPTY (no value, no formula)
[25]
    B,G  entered values: B=8, G=8
    C,H  =C24-((C23-C26)/3)   <- as written in C25  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.7739512533, H=0.8820232198
    D,I  =AVERAGE(C$17:C25)   <- as written in D25  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.8772805782, I=0.9426907183
    E,J  =SUM(C26:C97)/12   <- as written in E25  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=1.235684506, J=1.740089823
    F  EMPTY (no value, no formula)
[26]
    B,G  entered values: B=9, G=9
    C,H  =average(C23,C29)   <- as written in C26  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.7566020894, H=0.8653871254
    D,I  =AVERAGE(C$17:C26)   <- as written in D26  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.8652127293, I=0.934960359
    E,J  =SUM(C27:C98)/12   <- as written in E26  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=1.172634332, J=1.667974229
    F  EMPTY (no value, no formula)
[27]
    B,G  entered values: B=10, G=10
    C,H  =C26-((C26-C29)/3)   <- as written in C27  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.7392529255, H=0.848751031
    D,I  =AVERAGE(C$17:C27)   <- as written in D27  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.8537618381, I=0.9271231473
    E,J  =SUM(C28:C99)/12   <- as written in E27  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=1.111029922, J=1.597244976
    F  EMPTY (no value, no formula)
[28]
    B,G  entered values: B=11, G=11
    C,H  =C27-((C26-C29)/3)   <- as written in C28  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.7219037616, H=0.8321149366
    D,I  =AVERAGE(C$17:C28)   <- as written in D28  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.842773665, I=0.9192057964
    E,J  =SUM(C29:C100)/12   <- as written in E28  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=1.050871275, J=1.527902065
    F  EMPTY (no value, no formula)
[29]
    B,G  entered values: B=12, G=12
    C,H  =average(C23,C35)   <- as written in C29  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.7045545977, H=0.8154788422
    D,I  =AVERAGE(C$17:C29)   <- as written in D29  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.8321414291, I=0.9112268
    E,J  =SUM(C30:C101)/12   <- as written in E29  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.9921583919, J=1.459945495
    F  EMPTY (no value, no formula)
[30]
    B,G  entered values: B=13, G=13
    C,H  =C29-((C29-C32)/3)   <- as written in C30  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.6872054338, H=0.7988427478
    D,I  =AVERAGE(C$17:C30)   <- as written in D30  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.821788858, I=0.9031993677
    E,J  =SUM(C31:C102)/12   <- as written in E30  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.9348912724, J=1.393375266
    F  EMPTY (no value, no formula)
[31]
    B,G  entered values: B=14, G=14
    C,H  =C30-((C29-C32)/3)   <- as written in C31  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.6698562699, H=0.7822066534
    D,I  =AVERAGE(C$17:C31)   <- as written in D31  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.8116600188, I=0.8951331867
    E,J  =SUM(C32:C103)/12   <- as written in E31  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.8790699166, J=1.328191378
    F  EMPTY (no value, no formula)
[32]
    B,G  entered values: B=15, G=15
    C,H  =average(C29,C35)   <- as written in C32  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.652507106, H=0.765570559
    D,I  =AVERAGE(C$17:C32)   <- as written in D32  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.8017129618, I=0.8870355225
    E,J  =SUM(C33:C104)/12   <- as written in E32  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.8246943244, J=1.264393831
    F  EMPTY (no value, no formula)
[33]
    B,G  entered values: B=16, G=16
    C,H  =C32-((C32-C35)/3)   <- as written in C33  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.6351579422, H=0.7489344645
    D,I  =AVERAGE(C$17:C33)   <- as written in D33  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.7919156077, I=0.8789119308
    E,J  =SUM(C34:C105)/12   <- as written in E33  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.7717644959, J=1.201982626
    F  EMPTY (no value, no formula)
[34]
    B,G  entered values: B=17, G=17
    C,H  =C33-((C32-C35)/3)   <- as written in C34  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.6178087783, H=0.7322983701
    D,I  =AVERAGE(C$17:C34)   <- as written in D34  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.782243006, I=0.870766733
    E,J  =SUM(C35:C106)/12   <- as written in E34  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.7202804311, J=1.140957762
    F  EMPTY (no value, no formula)
[35]
    B,G  entered values: B=18, G=18
    C,H  =C9   <- as written in C35  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.6004596144, H=0.7156622757
    D,I  =AVERAGE(C$17:C35)   <- as written in D35  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.7726754591, I=0.8626033405
    E,J  =SUM(C36:C107)/12   <- as written in E35  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.6702421299, J=1.081319239
    F  EMPTY (no value, no formula)
[36]
    B,G  entered values: B=19, G=19
    C,H  =C35-((C35-C38)/3)   <- as written in C36  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.5774925241, H=0.6961090237
    D,I  =AVERAGE(C$17:C36)   <- as written in D36  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.7629163124, I=0.8542786247
    E,J  =SUM(C37:C108)/12   <- as written in E36  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.6221177529, J=1.023310154
    F  EMPTY (no value, no formula)
[37]
    B,G  entered values: B=20, G=20
    C,H  =C36-((C35-C38)/3)   <- as written in C37  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.5545254339, H=0.6765557717
    D,I  =AVERAGE(C$17:C37)   <- as written in D37  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.7529929372, I=0.8458156317
    E,J  =SUM(C38:C109)/12   <- as written in E37  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.5759073, J=0.966930506
    F  EMPTY (no value, no formula)
[38]
    B,G  entered values: B=21, G=21
    C,H  =average(C35,C41)   <- as written in C38  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.5315583437, H=0.6570025197
    D,I  =AVERAGE(C$17:C38)   <- as written in D38  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.7429277284, I=0.8372332175
    E,J  =SUM(C39:C110)/12   <- as written in E38  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.5316107714, J=0.912180296
    F  EMPTY (no value, no formula)
[39]
    B,G  entered values: B=22, G=22
    C,H  =C38-((C38-C41)/3)   <- as written in C39  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.5085912534, H=0.6374492677
    D,I  =AVERAGE(C$17:C39)   <- as written in D39  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.732739186, I=0.8285469588
    E,J  =SUM(C40:C111)/12   <- as written in E39  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.489228167, J=0.8590595237
    F  EMPTY (no value, no formula)
[40]
    B,G  entered values: B=23, G=23
    C,H  =C39-((C38-C41)/3)   <- as written in C40  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.4856241632, H=0.6178960157
    D,I  =AVERAGE(C$17:C40)   <- as written in D40  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.7224427267, I=0.8197698362
    E,J  =SUM(C41:C112)/12   <- as written in E40  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.4487594867, J=0.807568189
    F  EMPTY (no value, no formula)
[41]
    B,G  entered values: B=24, G=24
    C,H  =average(C35,C47)   <- as written in C41  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.4626570729, H=0.5983427637
    D,I  =AVERAGE(C$17:C41)   <- as written in D41  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.7120513006, I=0.8109127533
    E,J  =SUM(C42:C113)/12   <- as written in E41  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.4102047306, J=0.7577062921
    F  EMPTY (no value, no formula)
[42]
    B,G  entered values: B=25, G=25
    C,H  =C41-((C41-C44)/3)   <- as written in C42  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.4396899827, H=0.5787895118
    D,I  =AVERAGE(C$17:C42)   <- as written in D42  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.7015758653, I=0.8019849363
    E,J  =SUM(C43:C114)/12   <- as written in E42  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.3735638987, J=0.7094738328
    F  EMPTY (no value, no formula)
[43]
    B,G  entered values: B=26, G=26
    C,H  =C42-((C41-C44)/3)   <- as written in C43  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.4167228924, H=0.5592362598
    D,I  =AVERAGE(C$17:C43)   <- as written in D43  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.6910257552, I=0.7929942446
    E,J  =SUM(C44:C115)/12   <- as written in E43  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.338836991, J=0.6628708111
    F  EMPTY (no value, no formula)
[44]
    B,G  entered values: B=27, G=27
    C,H  =average(C41,C47)   <- as written in C44  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.3937558022, H=0.5396830078
    D,I  =AVERAGE(C$17:C44)   <- as written in D44  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.6804089711, I=0.7839474147
    E,J  =SUM(C45:C116)/12   <- as written in E44  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.3060240075, J=0.6178972271
    F  EMPTY (no value, no formula)
[45]
    B,G  entered values: B=28, G=28
    C,H  =C44-((C44-C47)/3)   <- as written in C45  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.370788712, H=0.5201297558
    D,I  =AVERAGE(C$17:C45)   <- as written in D45  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.6697324105, I=0.774850254
    E,J  =SUM(C46:C117)/12   <- as written in E45  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.2751249482, J=0.5745530808
    F  EMPTY (no value, no formula)
[46]
    B,G  entered values: B=29, G=29
    C,H  =C45-((C44-C47)/3)   <- as written in C46  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.3478216217, H=0.5005765038
    D,I  =AVERAGE(C$17:C46)   <- as written in D46  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.6590020508, I=0.7657077957
    E,J  =SUM(C47:C118)/12   <- as written in E46  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.246139813, J=0.5328383722
    F  EMPTY (no value, no formula)
[47]
    B,G  entered values: B=30, G=30
    C,H  =C10   <- as written in C47  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.3248545315, H=0.4810232518
    D,I  =AVERAGE(C$17:C47)   <- as written in D47  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.6482230986, I=0.7565244233
    E,J  =SUM(C48:C119)/12   <- as written in E47  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.2190686021, J=0.4927531012
    F  EMPTY (no value, no formula)
[48]
    B,G  entered values: B=31, G=31
    C,H  =C47-((C47-C50)/3)   <- as written in C48  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.303631399, H=0.4578785871
    D,I  =AVERAGE(C$17:C48)   <- as written in D48  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.637454608, I=0.7471917409
    E,J  =SUM(C49:C120)/12   <- as written in E48  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.1937659855, J=0.4545965523
    F  EMPTY (no value, no formula)
[49]
    B,G  entered values: B=32, G=32
    C,H  =C48-((C47-C50)/3)   <- as written in C49  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.2824082665, H=0.4347339224
    D,I  =AVERAGE(C$17:C49)   <- as written in D49  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.6266956279, I=0.7377233222
    E,J  =SUM(C50:C121)/12   <- as written in E49  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.1702319633, J=0.4183687254
    F  EMPTY (no value, no formula)
[50]
    B,G  entered values: B=33, G=33
    C,H  =average(C47,C53)   <- as written in C50  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.2611851341, H=0.4115892577
    D,I  =AVERAGE(C$17:C50)   <- as written in D50  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.6159453193, I=0.7281311438
    E,J  =SUM(C51:C122)/12   <- as written in E50  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.1484665354, J=0.3840696206
    F  EMPTY (no value, no formula)
[51]
    B,G  entered values: B=34, G=34
    C,H  =C50-((C50-C53)/3)   <- as written in C51  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.2399620016, H=0.3884445929
    D,I  =AVERAGE(C$17:C51)   <- as written in D51  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.6052029388, I=0.7184258138
    E,J  =SUM(C52:C123)/12   <- as written in E51  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.128469702, J=0.3516992378
    F  EMPTY (no value, no formula)
[52]
    B,G  entered values: B=35, G=35
    C,H  =C51-((C50-C53)/3)   <- as written in C52  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.2187388691, H=0.3652999282
    D,I  =AVERAGE(C$17:C52)   <- as written in D52  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.5944678257, I=0.7086167614
    E,J  =SUM(C53:C124)/12   <- as written in E52  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.1102414629, J=0.3212575772
    F  EMPTY (no value, no formula)
[53]
    B,G  entered values: B=36, G=36
    C,H  =average(C47,C59)   <- as written in C53  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.1975157366, H=0.3421552635
    D,I  =AVERAGE(C$17:C53)   <- as written in D53  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.5837393909, I=0.6987123966
    E,J  =SUM(C54:C125)/12   <- as written in E53  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.09378181817, J=0.2927446385
    F  EMPTY (no value, no formula)
[54]
    B,G  entered values: B=37, G=37
    C,H  =C53-((C53-C56)/3)   <- as written in C54  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.1762926042, H=0.3190105988
    D,I  =AVERAGE(C$17:C54)   <- as written in D54  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.573017107, I=0.688720244
    E,J  =SUM(C55:C126)/12   <- as written in E54  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.07909076782, J=0.266160422
    F  EMPTY (no value, no formula)
[55]
    B,G  entered values: B=38, G=38
    C,H  =C54-((C53-C56)/3)   <- as written in C55  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.1550694717, H=0.2958659341
    D,I  =AVERAGE(C$17:C55)   <- as written in D55  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.562300501, I=0.6786470566
    E,J  =SUM(C56:C127)/12   <- as written in E55  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.06616831184, J=0.2415049275
    F  EMPTY (no value, no formula)
[56]
    B,G  entered values: B=39, G=39
    C,H  =average(C53,C59)   <- as written in C56  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.1338463392, H=0.2727212694
    D,I  =AVERAGE(C$17:C56)   <- as written in D56  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.551589147, I=0.6684989119
    E,J  =SUM(C57:C128)/12   <- as written in E56  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.05501445024, J=0.218778155
    F  EMPTY (no value, no formula)
[57]
    B,G  entered values: B=40, G=40
    C,H  =C56-((C56-C59)/3)   <- as written in C57  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.1126232068, H=0.2495766047
    D,I  =AVERAGE(C$17:C57)   <- as written in D57  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.5408826606, I=0.6582812947
    E,J  =SUM(C58:C129)/12   <- as written in E57  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.04562918301, J=0.1979801046
    F  EMPTY (no value, no formula)
[58]
    B,G  entered values: B=41, G=41
    C,H  =C57-((C56-C59)/3)   <- as written in C58  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.09140007429, H=0.22643194
    D,I  =AVERAGE(C$17:C58)   <- as written in D58  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.5301806943, I=0.6479991672
    E,J  =SUM(C59:C130)/12   <- as written in E58  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.03801251015, J=0.1791107763
    F  EMPTY (no value, no formula)
[59]
    B,G  entered values: B=42, G=42
    C,H  =C11   <- as written in C59  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.07017694182, H=0.2032872753
    D,I  =AVERAGE(C$17:C59)   <- as written in D59  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.5194829326, I=0.6376570302
    E,J  =SUM(C60:C131)/12   <- as written in E59  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.03216443167, J=0.16217017
    F  EMPTY (no value, no formula)
[60]
    B,G  entered values: B=43, G=43
    C,H  =C59-((C59-C62)/3)   <- as written in C60  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.06432886333, H=0.1914575543
    D,I  =AVERAGE(C$17:C60)   <- as written in D60  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.5091385219, I=0.627516133
    E,J  =SUM(C61:C132)/12   <- as written in E60  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.02680369306, J=0.1462153738
    F  EMPTY (no value, no formula)
[61]
    B,G  entered values: B=44, G=44
    C,H  =C60-((C59-C62)/3)   <- as written in C61  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.05848078485, H=0.1796278334
    D,I  =AVERAGE(C$17:C61)   <- as written in D61  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.4991239055, I=0.6175630597
    E,J  =SUM(C62:C133)/12   <- as written in E61  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.02193029432, J=0.1312463877
    F  EMPTY (no value, no formula)
[62]
    B,G  entered values: B=45, G=45
    C,H  =average(C59,C65)   <- as written in C62  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.05263270636, H=0.1677981124
    D,I  =AVERAGE(C$17:C62)   <- as written in D62  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.4894175751, I=0.6077855608
    E,J  =SUM(C63:C134)/12   <- as written in E62  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.01754423545, J=0.1172632117
    F  EMPTY (no value, no formula)
[63]
    B,G  entered values: B=46, G=46
    C,H  =C62-((C62-C65)/3)   <- as written in C63  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.04678462788, H=0.1559683915
    D,I  =AVERAGE(C$17:C63)   <- as written in D63  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.4799998528, I=0.5981724295
    E,J  =SUM(C64:C135)/12   <- as written in E63  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.01364551646, J=0.1042658457
    F  EMPTY (no value, no formula)
[64]
    B,G  entered values: B=47, G=47
    C,H  =C63-((C62-C65)/3)   <- as written in C64  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.04093654939, H=0.1441386705
    D,I  =AVERAGE(C$17:C64)   <- as written in D64  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.4708527007, I=0.5887133929
    E,J  =SUM(C65:C136)/12   <- as written in E64  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.01023413735, J=0.09225428982
    F  EMPTY (no value, no formula)
[65]
    B,G  entered values: B=48, G=48
    C,H  =average(C59,C71)   <- as written in C65  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.03508847091, H=0.1323089495
    D,I  =AVERAGE(C$17:C65)   <- as written in D65  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.4619595531, I=0.5793990165
    E,J  =SUM(C66:C137)/12   <- as written in E65  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.007310098106, J=0.08122854403
    F  EMPTY (no value, no formula)
[66]
    B,G  entered values: B=49, G=49
    C,H  =C65-((C65-C68)/3)   <- as written in C66  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.02924039242, H=0.1204792286
    D,I  =AVERAGE(C$17:C66)   <- as written in D66  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.4533051699, I=0.5702206207
    E,J  =SUM(C67:C138)/12   <- as written in E66  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.004873398737, J=0.07118860831
    F  EMPTY (no value, no formula)
[67]
    B,G  entered values: B=50, G=50
    C,H  =C66-((C65-C68)/3)   <- as written in C67  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.02339231394, H=0.1086495076
    D,I  =AVERAGE(C$17:C67)   <- as written in D67  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.4448755061, I=0.5611702068
    E,J  =SUM(C68:C139)/12   <- as written in E67  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.002924039242, J=0.06213448268
    F  EMPTY (no value, no formula)
[68]
    B,G  entered values: B=51, G=51
    C,H  =average(C65,C71)   <- as written in C68  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.01754423545, H=0.09681978666
    D,I  =AVERAGE(C$17:C68)   <- as written in D68  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.436657597, I=0.552240391
    E,J  =SUM(C69:C140)/12   <- as written in E68  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.001462019621, J=0.05406616712
    F  EMPTY (no value, no formula)
[69]
    B,G  entered values: B=52, G=52
    C,H  =C68-((C68-C71)/3)   <- as written in C69  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.01169615697, H=0.0849900657
    D,I  =AVERAGE(C$17:C69)   <- as written in D69  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.4286394567, I=0.5434243471
    E,J  =SUM(C70:C141)/12   <- as written in E69  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.0004873398737, J=0.04698366165
    F  EMPTY (no value, no formula)
[70]
    B,G  entered values: B=53, G=53
    C,H  =C69-((C68-C71)/3)   <- as written in C70  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.005848078485, H=0.07316034474
    D,I  =AVERAGE(C$17:C70)   <- as written in D70  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.4208099867, I=0.5347157545
    E,J  =SUM(C71:C142)/12   <- as written in E70  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.04088696625
    F  EMPTY (no value, no formula)
[71]
    B,G  entered values: B=54, G=54
    C,H  =C12   <- as written in C71  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.06133062378
    D,I  =AVERAGE(C$17:C71)   <- as written in D71  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.413158896, I=0.5261087521
    E,J  =SUM(C72:C143)/12   <- as written in E71  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.03577608094
    F  EMPTY (no value, no formula)
[72]
    B,G  entered values: B=55, G=55
    C,H  =C71-((C71-C74)/3)   <- as written in C72  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.05707153977
    D,I  =AVERAGE(C$17:C72)   <- as written in D72  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.4057810586, I=0.5177330876
    E,J  =SUM(C73:C144)/12   <- as written in E72  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.03102011929
    F  EMPTY (no value, no formula)
[73]
    B,G  entered values: B=56, G=56
    C,H  =C72-((C71-C74)/3)   <- as written in C73  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.05281245575
    D,I  =AVERAGE(C$17:C73)   <- as written in D73  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3986620927, I=0.5095765853
    E,J  =SUM(C74:C145)/12   <- as written in E73  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.02661908131
    F  EMPTY (no value, no formula)
[74]
    B,G  entered values: B=57, G=57
    C,H  =average(C71,C77)   <- as written in C74  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.04855337174
    D,I  =AVERAGE(C$17:C74)   <- as written in D74  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3917886083, I=0.5016279092
    E,J  =SUM(C75:C146)/12   <- as written in E74  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.022572967
    F  EMPTY (no value, no formula)
[75]
    B,G  entered values: B=58, G=58
    C,H  =C74-((C74-C77)/3)   <- as written in C75  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.04429428772
    D,I  =AVERAGE(C$17:C75)   <- as written in D75  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3851481234, I=0.4938764919
    E,J  =SUM(C76:C147)/12   <- as written in E75  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.01888177635
    F  EMPTY (no value, no formula)
[76]
    B,G  entered values: B=59, G=59
    C,H  =C75-((C74-C77)/3)   <- as written in C76  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.04003520371
    D,I  =AVERAGE(C$17:C76)   <- as written in D76  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.378728988, I=0.4863124704
    E,J  =SUM(C77:C148)/12   <- as written in E76  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.01554550938
    F  EMPTY (no value, no formula)
[77]
    B,G  entered values: B=60, G=60
    C,H  =average(C71,C83)   <- as written in C77  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.03577611969
    D,I  =AVERAGE(C$17:C77)   <- as written in D77  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3725203161, I=0.4789266286
    E,J  =SUM(C78:C149)/12   <- as written in E77  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.01256416607
    F  EMPTY (no value, no formula)
[78]
    B,G  entered values: B=61, G=61
    C,H  =C77-((C77-C80)/3)   <- as written in C78  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.03151703568
    D,I  =AVERAGE(C$17:C78)   <- as written in D78  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3665119239, I=0.4717103448
    E,J  =SUM(C79:C150)/12   <- as written in E78  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.009937746431
    F  EMPTY (no value, no formula)
[79]
    B,G  entered values: B=62, G=62
    C,H  =C78-((C77-C80)/3)   <- as written in C79  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.02725795166
    D,I  =AVERAGE(C$17:C79)   <- as written in D79  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3606942743, I=0.4646555449
    E,J  =SUM(C80:C151)/12   <- as written in E79  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.007666250459
    F  EMPTY (no value, no formula)
[80]
    B,G  entered values: B=63, G=63
    C,H  =average(C77,C83)   <- as written in C80  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.02299886765
    D,I  =AVERAGE(C$17:C80)   <- as written in D80  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3550584263, I=0.4577546594
    E,J  =SUM(C81:C152)/12   <- as written in E80  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.005749678155
    F  EMPTY (no value, no formula)
[81]
    B,G  entered values: B=64, G=64
    C,H  =C80-((C80-C83)/3)   <- as written in C81  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.01873978363
    D,I  =AVERAGE(C$17:C81)   <- as written in D81  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3495959889, I=0.4510005844
    E,J  =SUM(C82:C153)/12   <- as written in E81  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.004188029519
    F  EMPTY (no value, no formula)
[82]
    B,G  entered values: B=65, G=65
    C,H  =C81-((C80-C83)/3)   <- as written in C82  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.01448069962
    D,I  =AVERAGE(C$17:C82)   <- as written in D82  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.34429908, I=0.4443866467
    E,J  =SUM(C83:C154)/12   <- as written in E82  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.002981304551
    F  EMPTY (no value, no formula)
[83]
    B,G  entered values: B=66, G=66
    C,H  =C13   <- as written in C83  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.0102216156
    D,I  =AVERAGE(C$17:C83)   <- as written in D83  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3391602878, I=0.4379065716
    E,J  =SUM(C84:C155)/12   <- as written in E83  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.002129503251
    F  EMPTY (no value, no formula)
[84]
    B,G  entered values: B=67, G=67
    C,H  =C83-((C83-C86)/3)   <- as written in C84  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.008518013002
    D,I  =AVERAGE(C$17:C84)   <- as written in D84  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3341726365, I=0.431592034
    E,J  =SUM(C85:C156)/12   <- as written in E84  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.001419668834
    F  EMPTY (no value, no formula)
[85]
    B,G  entered values: B=68, G=68
    C,H  =C84-((C83-C86)/3)   <- as written in C85  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.006814410402
    D,I  =AVERAGE(C$17:C85)   <- as written in D85  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3293295548, I=0.4254358365
    E,J  =SUM(C86:C157)/12   <- as written in E85  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.0008518013002
    F  EMPTY (no value, no formula)
[86]
    B,G  entered values: B=69, G=69
    C,H  =average(C83,C89)   <- as written in C86  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.005110807801
    D,I  =AVERAGE(C$17:C86)   <- as written in D86  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3246248469, I=0.4194311933
    E,J  =SUM(C87:C158)/12   <- as written in E86  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.0004259006501
    F  EMPTY (no value, no formula)
[87]
    B,G  entered values: B=70, G=70
    C,H  =C86-((C86-C89)/3)   <- as written in C87  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.003407205201
    D,I  =AVERAGE(C$17:C87)   <- as written in D87  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.3200526659, I=0.4135717005
    E,J  =SUM(C88:C159)/12   <- as written in E87  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0.0001419668834
    F  EMPTY (no value, no formula)
[88]
    B,G  entered values: B=71, G=71
    C,H  =C87-((C86-C89)/3)   <- as written in C88  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0, H=0.0017036026
    D,I  =AVERAGE(C$17:C88)   <- as written in D88  (pattern 2 of 3 in this row)  fmt 0.00
        values: D=0.31560749, I=0.4078513102
    E,J  =SUM(C89:C160)/12   <- as written in E88  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0, J=0
    F  EMPTY (no value, no formula)
[89]
    B,G  entered values: B=72, G=72
    C,H  entered values: C=0, H=0  fmt 0.00
    D,I  =AVERAGE(C$17:C89)   <- as written in D89  (pattern 1 of 2 in this row)  fmt 0.00
        values: D=0.3112840997, I=0.402264306
    E,J  =SUM(C90:C161)/12   <- as written in E89  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=0, J=0
    F  EMPTY (no value, no formula)
```
