# RCT Coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Coverage rates for 12-23 months old children enrolled in RCT by study arm (N=11,197)"
[2] B="Low flat" | E="Low sharp" | H="High flat" | K="High sharp" | N="Easypaisa high flat" | Q="SMS" | T="Control" | W="Total"
[3] B="Age eligible" | C="Vaccinated" | D="Coverage" | E="Age eligible" | F="Vaccinated" | G="Coverage" | H="Age eligible" | I="Vaccinated" | J="Coverage" | K="Age eligible" | L="Vaccinated" | M="Coverage" | N="Age eligible" | O="Vaccinated" | P="Coverage" | Q="Age eligible" | R="Vaccinated" | S="Coverage" | T="Age eligible" | U="Vaccinated" | V="Coverage" | W="Age eligible" | X="Vaccinated" | Y="Coverage"
[4] A="bcg"
    B:C,E:F,H:I,K:L,N:O,Q:R,T:U,W:X  entered values: B=191, C=191, E=187, F=187, H=190, I=190, K=204, L=203, N=185, O=185, Q=216, R=215, T=194, U=194, W=1367, X=1365  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C4/B4   <- as written in D4  fmt 0.0%
        values: D=1, G=1, J=1, M=0.9950980392, P=1, S=0.9953703704, V=1, Y=0.9985369422
[5] A="penta1"
    B:C,E:F,H:I,K:L,N:O,Q:R,T:U,W:X  entered values: B=214, C=213, E=199, F=196, H=209, I=207, K=219, L=218, N=201, O=199, Q=235, R=233, T=212, U=211, W=1489, X=1477  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C5/B5   <- as written in D5  fmt 0.0%
        values: D=0.9953271028, G=0.9849246231, J=0.990430622, M=0.99543379, P=0.9900497512, S=0.9914893617, V=0.9952830189, Y=0.9919408999
[6] A="opv0"
    B:C,E:F,H:I,K:L,N:O,Q:R,T:U,W:X  entered values: B=138, C=138, E=123, F=123, H=138, I=138, K=145, L=144, N=127, O=127, Q=156, R=155, T=126, U=126, W=953, X=951  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C6/B6   <- as written in D6  fmt 0.0%
        values: D=1, G=1, J=1, M=0.9931034483, P=1, S=0.9935897436, V=1, Y=0.9979013641
[7] A="opv1"
    B:C,E:F,H:I,K:L,O,R,U,W:X  entered values: B=214, C=213, E=199, F=196, H=209, I=207, K=219, L=218, O=199, R=233, U=211, W=1489, X=1477  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C7/B7   <- as written in D7  fmt 0.0%
        values: D=0.9953271028, G=0.9849246231, J=0.990430622, M=0.99543379, P=0.9900497512, S=0.9914893617, V=0.9952830189, Y=0.9919408999
    N,Q,T  entered values: N=201, Q=235, T=212
[8] A="pcv1"
    B:C,E:F,H:I,K:L,O,R,U,W:X  entered values: B=208, C=207, E=198, F=195, H=203, I=201, K=216, L=215, O=197, R=232, U=210, W=1469, X=1457  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C8/B8   <- as written in D8  fmt 0.0%
        values: D=0.9951923077, G=0.9848484848, J=0.9901477833, M=0.9953703704, P=0.9899497487, S=0.9914529915, V=0.9952606635, Y=0.9918311777
    N,Q,T  entered values: N=199, Q=234, T=211
[9] A="rota1"
    B:C,E:F,H:I,K:L,O,R,U,W:X  entered values: B=26, C=7, E=29, F=8, H=25, I=7, K=29, L=7, O=7, R=12, U=8, W=204, X=56  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C9/B9   <- as written in D9  fmt 0.0%
        values: D=0.2692307692, G=0.275862069, J=0.28, M=0.2413793103, P=0.2058823529, S=0.3529411765, V=0.2962962963, Y=0.2745098039
    N,Q,T  entered values: N=34, Q=34, T=27
[10] A="penta2"
    B:C,E:F,H:I,K:L,O,R,U,W:X  entered values: B=214, C=197, E=196, F=187, H=207, I=199, K=217, L=199, O=185, R=207, U=186, W=1479, X=1360  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C10/B10   <- as written in D10  fmt 0.0%
        values: D=0.9205607477, G=0.9540816327, J=0.961352657, M=0.9170506912, P=0.925, S=0.8884120172, V=0.8773584906, Y=0.9195402299
    N,Q,T  entered values: N=200, Q=233, T=212
[11] A="opv2"
    B:C,E:F,H:I,K:L,O,R,U,W:X  entered values: B=214, C=197, E=196, F=187, H=207, I=199, K=217, L=199, O=185, R=207, U=186, W=1479, X=1360  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C11/B11   <- as written in D11  fmt 0.0%
        values: D=0.9205607477, G=0.9540816327, J=0.961352657, M=0.9170506912, P=0.925, S=0.8884120172, V=0.8773584906, Y=0.9195402299
    N,Q,T  entered values: N=200, Q=233, T=212
[12] A="pcv2"
    B:C,E:F,H:I,K:L,O,R,U,W:X  entered values: B=214, C=197, E=196, F=187, H=207, I=199, K=217, L=199, O=185, R=207, U=186, W=1479, X=1360  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C12/B12   <- as written in D12  fmt 0.0%
        values: D=0.9205607477, G=0.9540816327, J=0.961352657, M=0.9170506912, P=0.925, S=0.8884120172, V=0.8773584906, Y=0.9195402299
    N,Q,T  entered values: N=200, Q=233, T=212
[13] A="rota2"
    B:C,E:F,H:I,K:L,O,R,U,W:X  entered values: B=8, C=5, E=8, F=3, H=6, I=3, K=7, L=4, O=5, R=5, U=4, W=54, X=29  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C13/B13   <- as written in D13  fmt 0.0%
        values: D=0.625, G=0.375, J=0.5, M=0.5714285714, P=0.7142857143, S=0.4545454545, V=0.5714285714, Y=0.537037037
    N,Q,T  entered values: N=7, Q=11, T=7
[14] A="penta3"
    B:C,E:F,H:I,K:L,O,R,U,W:X  entered values: B=195, C=164, E=187, F=167, H=199, I=168, K=201, L=173, O=159, R=181, U=147, W=1359, X=1159  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C14/B14   <- as written in D14  fmt 0.0%
        values: D=0.841025641, G=0.8930481283, J=0.8442211055, M=0.8606965174, P=0.8641304348, S=0.8743961353, V=0.7903225806, Y=0.8528329654
    N,Q,T  entered values: N=184, Q=207, T=186
[15] A="opv3"
    B:C,E:F,H:I,K:L,O,R,U,W:X  entered values: B=195, C=164, E=187, F=167, H=199, I=168, K=201, L=173, O=159, R=181, U=147, W=1359, X=1159  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C15/B15   <- as written in D15  fmt 0.0%
        values: D=0.841025641, G=0.8930481283, J=0.8442211055, M=0.8606965174, P=0.8641304348, S=0.8743961353, V=0.7903225806, Y=0.8528329654
    N,Q,T  entered values: N=184, Q=207, T=186
[16] A="pcv3"
    B:C,E:F,H:I,K:L,O,R,U,W:X  entered values: B=195, C=164, E=187, F=167, H=199, I=168, K=201, L=173, O=159, R=181, U=147, W=1359, X=1159  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C16/B16   <- as written in D16  fmt 0.0%
        values: D=0.841025641, G=0.8930481283, J=0.8442211055, M=0.8606965174, P=0.8641304348, S=0.8743961353, V=0.7903225806, Y=0.8528329654
    N,Q,T  entered values: N=184, Q=207, T=186
[17] A="measles1"
    B:C,E:F,H:I,K:L,O,R,U,W:X  entered values: B=215, C=149, E=199, F=136, H=209, I=153, K=219, L=153, O=140, R=165, U=129, W=1492, X=1025  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C17/B17   <- as written in D17  fmt 0.0%
        values: D=0.6930232558, G=0.6834170854, J=0.7320574163, M=0.698630137, P=0.6930693069, S=0.7021276596, V=0.6056338028, Y=0.686997319
    N,Q,T  entered values: N=202, Q=235, T=213
[18] B="Coverage rates for 15-23 months old children enrolled in RCT by study arm (N=180)"
[19] A="measles2"
    B:C,E:F,H:I,K:L,N:O,Q:R,T:U,W:X  entered values: B=26, C=11, E=11, F=4, H=33, I=15, K=29, L=7, N=34, O=13, Q=25, R=7, T=22, U=8, W=180, X=65  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    D,G,J,M,P,S,V,Y  =C19/B19   <- as written in D19  fmt 0.0%
        values: D=0.4230769231, G=0.3636363636, J=0.4545454545, M=0.2413793103, P=0.3823529412, S=0.28, V=0.3636363636, Y=0.3611111111
```
