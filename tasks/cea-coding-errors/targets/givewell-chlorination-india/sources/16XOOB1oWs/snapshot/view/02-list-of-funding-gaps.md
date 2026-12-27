# List of funding gaps

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Funding gaps" | I="Size of gap (USD Millions)" | N="Criteria for prioritization"
[2] A="Charity name" | B="CEA sheet name" [note] | C="Charity RFMF sheet name" [note] | D="Funding gap RFMF ID" [note] | E="Funding gap CEA column name" [note] | F="Funding gap RFMF name (not used in size of gap)" | G="Top charity funding gaps (following our November 2020 recommendations to Open Philanthropy)" [note] | H="Duplicate funding gap check" | L="Total" | M="Checksum" | N="Expansion or extension?" [note] | O="Cost-effectiveness in multiples of cash, including all adjustments" | P="Notes on prioritization"
    I:K  entered values: I=2021, J=2022, K=2023
[3] A:B="Helen Keller International" | C="RFMF_HKI" | E="Cameroon" | P="Consider for January"
    D  entered values: D=6
    F  =index(indirect(C3&"!A:A"),match("Project",indirect(C3&"!A:A"),0)+D3)   <- as written in F3  (pattern 1 of 8 in this row)
        values: F=Cameroon
    G  =A3&": "&F3   <- as written in G3  (pattern 2 of 8 in this row)
        values: G=Helen Keller International: Cameroon
    H  =if(countif(G:G,G3)<>1,"Error","OK")   <- as written in H3  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C3&"!$A$1:$Z$99"),match("Project",indirect($C3&"!$A:$A"),0)+$D3,match(I$2,indirect($C3&"!$9:$9"),0))   <- as written in I3  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=1.35791719, J=1.214105, K=1.214105
    L  =sum(I3:K3)   <- as written in L3  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=3.78612719
    M  =if(index(indirect($C3&"!$A$1:$Z$99"),match("Project",indirect($C3&"!$A:$A"),0)+D3,match("Total",indirect($C3&"!$9:$9"),0))-L3=0,"OK","Error")   <- as written in M3  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C3&"!$A$1:$Z$99"),match($F3,indirect($C3&"!$A:$A"),0),match("Expansion or extension?",indirect($C3&"!$9:9"),0))   <- as written in N3  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E3="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B3&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B3&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B3&"!A:A"),0)),,match(E3,indirect(B3&"!$b$1:$xxx$1"),0)),"'"&E3&"' not found in CEA"))   <- as written in O3  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=15.26051955
[4] A:B="Sightsavers" | C="RFMF_Sightsavers" | E="Chad" | P="Consider for January"
    D  entered values: D=3
    F  =index(indirect(C4&"!A:A"),match("Project",indirect(C4&"!A:A"),0)+D4)   <- as written in F4  (pattern 1 of 8 in this row)
        values: F=Chad
    G  =A4&": "&F4   <- as written in G4  (pattern 2 of 8 in this row)
        values: G=Sightsavers: Chad
    H  =if(countif(G:G,G4)<>1,"Error","OK")   <- as written in H4  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C4&"!$A$1:$Z$99"),match("Project",indirect($C4&"!$A:$A"),0)+$D4,match(I$2,indirect($C4&"!$9:$9"),0))   <- as written in I4  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=2.581100114, J=0.9999736071, K=1.803005462
    L  =sum(I4:K4)   <- as written in L4  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=5.384079182
    M  =if(index(indirect($C4&"!$A$1:$Z$99"),match("Project",indirect($C4&"!$A:$A"),0)+D4,match("Total",indirect($C4&"!$9:$9"),0))-L4=0,"OK","Error")   <- as written in M4  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C4&"!$A$1:$Z$99"),match($F4,indirect($C4&"!$A:$A"),0),match("Expansion or extension?",indirect($C4&"!$9:9"),0))   <- as written in N4  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E4="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B4&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B4&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B4&"!A:A"),0)),,match(E4,indirect(B4&"!$b$1:$xxx$1"),0)),"'"&E4&"' not found in CEA"))   <- as written in O4  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=14.13786223
[5] A="Against Malaria Foundation" | B="AMF" | C="RFMF_AMF" | E="Overall" | P="Consider for January"
    D  entered values: D=1
    F  =index(indirect(C5&"!A:A"),match("Project",indirect(C5&"!A:A"),0)+D5)   <- as written in F5  (pattern 1 of 8 in this row)
        values: F=Current countries of operation, distribu…
    G  =A5&": "&F5   <- as written in G5  (pattern 2 of 8 in this row)
        values: G=Against Malaria Foundation: Current coun…
    H  =if(countif(G:G,G5)<>1,"Error","OK")   <- as written in H5  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C5&"!$A$1:$Z$99"),match("Project",indirect($C5&"!$A:$A"),0)+$D5,match(I$2,indirect($C5&"!$11:$11"),0))   <- as written in I5  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=37.80389109
    L  =sum(I5:K5)   <- as written in L5  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=37.80389109
    M  =if(index(indirect($C5&"!$A$1:$Z$99"),match("Project",indirect($C5&"!$A:$A"),0)+D5,match("Total",indirect($C5&"!$11:$11"),0))-L5=0,"OK","Error")   <- as written in M5  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C5&"!$A$1:$Z$99"),match($F5,indirect($C5&"!$A:$A"),0),match("Expansion or extension?",indirect($C5&"!$11:11"),0))   <- as written in N5  (pattern 7 of 8 in this row)
        values: N=Extension
    O  =if(E5="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B5&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B5&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B5&"!A:A"),0)),,match(E5,indirect(B5&"!$b$1:$xxx$1"),0)),"'"&E5&"' not found in CEA"))   <- as written in O5  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=15.43791559
[6] A:B="Helen Keller International" | C="RFMF_HKI" | E="Kenya" | P="Consider for January"
    D  entered values: D=5
    F  =index(indirect(C6&"!A:A"),match("Project",indirect(C6&"!A:A"),0)+D6)   <- as written in F6  (pattern 1 of 8 in this row)
        values: F=Kenya
    G  =A6&": "&F6   <- as written in G6  (pattern 2 of 8 in this row)
        values: G=Helen Keller International: Kenya
    H  =if(countif(G:G,G6)<>1,"Error","OK")   <- as written in H6  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C6&"!$A$1:$Z$99"),match("Project",indirect($C6&"!$A:$A"),0)+$D6,match(I$2,indirect($C6&"!$9:$9"),0))   <- as written in I6  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=1.29613161, J=1.125, K=1.125
    L  =sum(I6:K6)   <- as written in L6  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=3.54613161
    M  =if(index(indirect($C6&"!$A$1:$Z$99"),match("Project",indirect($C6&"!$A:$A"),0)+D6,match("Total",indirect($C6&"!$9:$9"),0))-L6=0,"OK","Error")   <- as written in M6  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C6&"!$A$1:$Z$99"),match($F6,indirect($C6&"!$A:$A"),0),match("Expansion or extension?",indirect($C6&"!$9:9"),0))   <- as written in N6  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E6="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B6&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B6&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B6&"!A:A"),0)),,match(E6,indirect(B6&"!$b$1:$xxx$1"),0)),"'"&E6&"' not found in CEA"))   <- as written in O6  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=10.3220314
[7] A:B="Malaria Consortium" | C="RFMF_MC" | E="Burkina Faso" | P="Consider for January"
    D  entered values: D=2
    F  =index(indirect(C7&"!A:A"),match("Project",indirect(C7&"!A:A"),0)+D7)   <- as written in F7  (pattern 1 of 8 in this row)
        values: F=Maintain 2020 scale in Burkina Faso in 2…
    G  =A7&": "&F7   <- as written in G7  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2020 scale …
    H  =if(countif(G:G,G7)<>1,"Error","OK")   <- as written in H7  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C7&"!$A$1:$Z$99"),match("Project",indirect($C7&"!$A:$A"),0)+$D7,match(I$2,indirect($C7&"!$9:$9"),0))   <- as written in I7  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=-, J=-, K=8.024466449
    L  =sum(I7:K7)   <- as written in L7  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=8.024466449
    M  =if(index(indirect($C7&"!$A$1:$Z$99"),match("Project",indirect($C7&"!$A:$A"),0)+D7,match("Total",indirect($C7&"!$9:$9"),0))-L7=0,"OK","Error")   <- as written in M7  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C7&"!$A$1:$Z$99"),match($F7,indirect($C7&"!$A:$A"),0),match("Expansion or extension?",indirect($C7&"!$9:9"),0))   <- as written in N7  (pattern 7 of 8 in this row)
        values: N=Extension
    O  =if(E7="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B7&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B7&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B7&"!A:A"),0)),,match(E7,indirect(B7&"!$b$1:$xxx$1"),0)),"'"&E7&"' not found in CEA"))   <- as written in O7  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=20.48279489
[8] A:B="Malaria Consortium" | C="RFMF_MC" | E="Burkina Faso" | P="Consider for January"
    D  entered values: D=6
    F  =index(indirect(C8&"!A:A"),match("Project",indirect(C8&"!A:A"),0)+D8)   <- as written in F8  (pattern 1 of 8 in this row)
        values: F=Maintain 2021 expansion in Burkina Faso …
    G  =A8&": "&F8   <- as written in G8  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2021 expans…
    H  =if(countif(G:G,G8)<>1,"Error","OK")   <- as written in H8  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C8&"!$A$1:$Z$99"),match("Project",indirect($C8&"!$A:$A"),0)+$D8,match(I$2,indirect($C8&"!$9:$9"),0))   <- as written in I8  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=-, J=-, K=0.7914645732
    L  =sum(I8:K8)   <- as written in L8  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=0.7914645732
    M  =if(index(indirect($C8&"!$A$1:$Z$99"),match("Project",indirect($C8&"!$A:$A"),0)+D8,match("Total",indirect($C8&"!$9:$9"),0))-L8=0,"OK","Error")   <- as written in M8  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C8&"!$A$1:$Z$99"),match($F8,indirect($C8&"!$A:$A"),0),match("Expansion or extension?",indirect($C8&"!$9:9"),0))   <- as written in N8  (pattern 7 of 8 in this row)
        values: N=Extension of expansion
    O  =if(E8="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B8&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B8&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B8&"!A:A"),0)),,match(E8,indirect(B8&"!$b$1:$xxx$1"),0)),"'"&E8&"' not found in CEA"))   <- as written in O8  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=20.48279489
[9] A:B="Malaria Consortium" | C="RFMF_MC" | E="Nigeria" | P="Consider for January"
    D  entered values: D=4
    F  =index(indirect(C9&"!A:A"),match("Project",indirect(C9&"!A:A"),0)+D9)   <- as written in F9  (pattern 1 of 8 in this row)
        values: F=Maintain 2020 scale in Nigeria in 2023
    G  =A9&": "&F9   <- as written in G9  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2020 scale …
    H  =if(countif(G:G,G9)<>1,"Error","OK")   <- as written in H9  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C9&"!$A$1:$Z$99"),match("Project",indirect($C9&"!$A:$A"),0)+$D9,match(I$2,indirect($C9&"!$9:$9"),0))   <- as written in I9  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=-, J=-, K=19.75993208
    L  =sum(I9:K9)   <- as written in L9  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=19.75993208
    M  =if(index(indirect($C9&"!$A$1:$Z$99"),match("Project",indirect($C9&"!$A:$A"),0)+D9,match("Total",indirect($C9&"!$9:$9"),0))-L9=0,"OK","Error")   <- as written in M9  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C9&"!$A$1:$Z$99"),match($F9,indirect($C9&"!$A:$A"),0),match("Expansion or extension?",indirect($C9&"!$9:9"),0))   <- as written in N9  (pattern 7 of 8 in this row)
        values: N=Extension
    O  =if(E9="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B9&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B9&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B9&"!A:A"),0)),,match(E9,indirect(B9&"!$b$1:$xxx$1"),0)),"'"&E9&"' not found in CEA"))   <- as written in O9  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=14.20901498
[10] A:B="Malaria Consortium" | C="RFMF_MC" | E="Nigeria" | P="Consider for January"
    D  entered values: D=8
    F  =index(indirect(C10&"!A:A"),match("Project",indirect(C10&"!A:A"),0)+D10)   <- as written in F10  (pattern 1 of 8 in this row)
        values: F=Maintain 2021 expansion in Nigeria in 20…
    G  =A10&": "&F10   <- as written in G10  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2021 expans…
    H  =if(countif(G:G,G10)<>1,"Error","OK")   <- as written in H10  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C10&"!$A$1:$Z$99"),match("Project",indirect($C10&"!$A:$A"),0)+$D10,match(I$2,indirect($C10&"!$9:$9"),0))   <- as written in I10  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=-, J=-, K=5.655587185
    L  =sum(I10:K10)   <- as written in L10  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=5.655587185
    M  =if(index(indirect($C10&"!$A$1:$Z$99"),match("Project",indirect($C10&"!$A:$A"),0)+D10,match("Total",indirect($C10&"!$9:$9"),0))-L10=0,"OK","Error")   <- as written in M10  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C10&"!$A$1:$Z$99"),match($F10,indirect($C10&"!$A:$A"),0),match("Expansion or extension?",indirect($C10&"!$9:9"),0))   <- as written in N10  (pattern 7 of 8 in this row)
        values: N=Extension of expansion
    O  =if(E10="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B10&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B10&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B10&"!A:A"),0)),,match(E10,indirect(B10&"!$b$1:$xxx$1"),0)),"'"&E10&"' not found in CEA"))   <- as written in O10  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=14.20901498
[11] A:B="Malaria Consortium" | C="RFMF_MC" | E="Togo" | P="Consider for January"
    D  entered values: D=5
    F  =index(indirect(C11&"!A:A"),match("Project",indirect(C11&"!A:A"),0)+D11)   <- as written in F11  (pattern 1 of 8 in this row)
        values: F=Maintain 2020 scale in Togo in 2023
    G  =A11&": "&F11   <- as written in G11  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2020 scale …
    H  =if(countif(G:G,G11)<>1,"Error","OK")   <- as written in H11  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C11&"!$A$1:$Z$99"),match("Project",indirect($C11&"!$A:$A"),0)+$D11,match(I$2,indirect($C11&"!$9:$9"),0))   <- as written in I11  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=-, J=-, K=2.083888122
    L  =sum(I11:K11)   <- as written in L11  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=2.083888122
    M  =if(index(indirect($C11&"!$A$1:$Z$99"),match("Project",indirect($C11&"!$A:$A"),0)+D11,match("Total",indirect($C11&"!$9:$9"),0))-L11=0,"OK","Error")   <- as written in M11  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C11&"!$A$1:$Z$99"),match($F11,indirect($C11&"!$A:$A"),0),match("Expansion or extension?",indirect($C11&"!$9:9"),0))   <- as written in N11  (pattern 7 of 8 in this row)
        values: N=Extension
    O  =if(E11="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B11&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B11&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B11&"!A:A"),0)),,match(E11,indirect(B11&"!$b$1:$xxx$1"),0)),"'"&E11&"' not found in CEA"))   <- as written in O11  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=11.77351092
[12] A:B="SCI Foundation" | C="RFMF_SCI" | E="Overall" | P="Consider for January"
    D  entered values: D=1
    F  =index(indirect(C12&"!A:A"),match("Project",indirect(C12&"!A:A"),0)+D12)   <- as written in F12  (pattern 1 of 8 in this row)
        values: F=Maintenance of 2021 scale
    G  =A12&": "&F12   <- as written in G12  (pattern 2 of 8 in this row)
        values: G=SCI Foundation: Maintenance of 2021 scal…
    H  =if(countif(G:G,G12)<>1,"Error","OK")   <- as written in H12  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C12&"!$A$1:$Z$99"),match("Project",indirect($C12&"!$A:$A"),0)+$D12,match(I$2,indirect($C12&"!$9:$9"),0))   <- as written in I12  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=10.12794527
    L  =sum(I12:K12)   <- as written in L12  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=10.12794527
    M  =if(index(indirect($C12&"!$A$1:$Z$99"),match("Project",indirect($C12&"!$A:$A"),0)+D12,match("Total",indirect($C12&"!$9:$9"),0))-L12=0,"OK","Error")   <- as written in M12  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C12&"!$A$1:$Z$99"),match($F12,indirect($C12&"!$A:$A"),0),match("Expansion or extension?",indirect($C12&"!$9:9"),0))   <- as written in N12  (pattern 7 of 8 in this row)
        values: N=Extension
    O  =if(E12="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B12&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B12&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B12&"!A:A"),0)),,match(E12,indirect(B12&"!$b$1:$xxx$1"),0)),"'"&E12&"' not found in CEA"))   <- as written in O12  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=9.88627329
[13] A:B="SCI Foundation" | C="RFMF_SCI" | E="Overall" | P="Consider for January"
    D  entered values: D=2
    F  =index(indirect(C13&"!A:A"),match("Project",indirect(C13&"!A:A"),0)+D13)   <- as written in F13  (pattern 1 of 8 in this row)
        values: F=Expansion in 2022
    G  =A13&": "&F13   <- as written in G13  (pattern 2 of 8 in this row)
        values: G=SCI Foundation: Expansion in 2022
    H  =if(countif(G:G,G13)<>1,"Error","OK")   <- as written in H13  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C13&"!$A$1:$Z$99"),match("Project",indirect($C13&"!$A:$A"),0)+$D13,match(I$2,indirect($C13&"!$9:$9"),0))   <- as written in I13  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=5.932825688, K=0
    L  =sum(I13:K13)   <- as written in L13  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=5.932825688
    M  =if(index(indirect($C13&"!$A$1:$Z$99"),match("Project",indirect($C13&"!$A:$A"),0)+D13,match("Total",indirect($C13&"!$9:$9"),0))-L13=0,"OK","Error")   <- as written in M13  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C13&"!$A$1:$Z$99"),match($F13,indirect($C13&"!$A:$A"),0),match("Expansion or extension?",indirect($C13&"!$9:9"),0))   <- as written in N13  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E13="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B13&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B13&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B13&"!A:A"),0)),,match(E13,indirect(B13&"!$b$1:$xxx$1"),0)),"'"&E13&"' not found in CEA"))   <- as written in O13  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=9.88627329
[14] A:B="SCI Foundation" | C="RFMF_SCI" | E="Overall" | P="Consider for January"
    D  entered values: D=3
    F  =index(indirect(C14&"!A:A"),match("Project",indirect(C14&"!A:A"),0)+D14)   <- as written in F14  (pattern 1 of 8 in this row)
        values: F=Maintenance of 2022 expansion
    G  =A14&": "&F14   <- as written in G14  (pattern 2 of 8 in this row)
        values: G=SCI Foundation: Maintenance of 2022 expa…
    H  =if(countif(G:G,G14)<>1,"Error","OK")   <- as written in H14  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C14&"!$A$1:$Z$99"),match("Project",indirect($C14&"!$A:$A"),0)+$D14,match(I$2,indirect($C14&"!$9:$9"),0))   <- as written in I14  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=5.327941173
    L  =sum(I14:K14)   <- as written in L14  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=5.327941173
    M  =if(index(indirect($C14&"!$A$1:$Z$99"),match("Project",indirect($C14&"!$A:$A"),0)+D14,match("Total",indirect($C14&"!$9:$9"),0))-L14=0,"OK","Error")   <- as written in M14  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C14&"!$A$1:$Z$99"),match($F14,indirect($C14&"!$A:$A"),0),match("Expansion or extension?",indirect($C14&"!$9:9"),0))   <- as written in N14  (pattern 7 of 8 in this row)
        values: N=Extension
    O  =if(E14="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B14&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B14&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B14&"!A:A"),0)),,match(E14,indirect(B14&"!$b$1:$xxx$1"),0)),"'"&E14&"' not found in CEA"))   <- as written in O14  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=9.88627329
[15] A:B="SCI Foundation" | C="RFMF_SCI" | E="Overall" | P="Consider for January"
    D  entered values: D=4
    F  =index(indirect(C15&"!A:A"),match("Project",indirect(C15&"!A:A"),0)+D15)   <- as written in F15  (pattern 1 of 8 in this row)
        values: F=Expansion in 2023
    G  =A15&": "&F15   <- as written in G15  (pattern 2 of 8 in this row)
        values: G=SCI Foundation: Expansion in 2023
    H  =if(countif(G:G,G15)<>1,"Error","OK")   <- as written in H15  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C15&"!$A$1:$Z$99"),match("Project",indirect($C15&"!$A:$A"),0)+$D15,match(I$2,indirect($C15&"!$9:$9"),0))   <- as written in I15  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=1.497659985
    L  =sum(I15:K15)   <- as written in L15  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=1.497659985
    M  =if(index(indirect($C15&"!$A$1:$Z$99"),match("Project",indirect($C15&"!$A:$A"),0)+D15,match("Total",indirect($C15&"!$9:$9"),0))-L15=0,"OK","Error")   <- as written in M15  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C15&"!$A$1:$Z$99"),match($F15,indirect($C15&"!$A:$A"),0),match("Expansion or extension?",indirect($C15&"!$9:9"),0))   <- as written in N15  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E15="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B15&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B15&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B15&"!A:A"),0)),,match(E15,indirect(B15&"!$b$1:$xxx$1"),0)),"'"&E15&"' not found in CEA"))   <- as written in O15  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=9.88627329
[16] A:B="Sightsavers" | C="RFMF_Sightsavers" | E="Senegal" | P="Consider for January"
    D  entered values: D=1
    F  =index(indirect(C16&"!A:A"),match("Project",indirect(C16&"!A:A"),0)+D16)   <- as written in F16  (pattern 1 of 8 in this row)
        values: F=Senegal
    G  =A16&": "&F16   <- as written in G16  (pattern 2 of 8 in this row)
        values: G=Sightsavers: Senegal
    H  =if(countif(G:G,G16)<>1,"Error","OK")   <- as written in H16  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C16&"!$A$1:$Z$99"),match("Project",indirect($C16&"!$A:$A"),0)+$D16,match(I$2,indirect($C16&"!$9:$9"),0))   <- as written in I16  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0.3416582934, J=0.4335517963, K=0.5211497774
    L  =sum(I16:K16)   <- as written in L16  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=1.296359867
    M  =if(index(indirect($C16&"!$A$1:$Z$99"),match("Project",indirect($C16&"!$A:$A"),0)+D16,match("Total",indirect($C16&"!$9:$9"),0))-L16=0,"OK","Error")   <- as written in M16  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C16&"!$A$1:$Z$99"),match($F16,indirect($C16&"!$A:$A"),0),match("Expansion or extension?",indirect($C16&"!$9:9"),0))   <- as written in N16  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E16="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B16&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B16&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B16&"!A:A"),0)),,match(E16,indirect(B16&"!$b$1:$xxx$1"),0)),"'"&E16&"' not found in CEA"))   <- as written in O16  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=3.509179925
[17] A:B="Sightsavers" | C="RFMF_Sightsavers" | E="assess qualitatively" | P="Consider for January"
    D  entered values: D=2
    F  =index(indirect(C17&"!A:A"),match("Project",indirect(C17&"!A:A"),0)+D17)   <- as written in F17  (pattern 1 of 8 in this row)
        values: F=Nigeria impact assessment surveys
    G  =A17&": "&F17   <- as written in G17  (pattern 2 of 8 in this row)
        values: G=Sightsavers: Nigeria impact assessment s…
    H  =if(countif(G:G,G17)<>1,"Error","OK")   <- as written in H17  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C17&"!$A$1:$Z$99"),match("Project",indirect($C17&"!$A:$A"),0)+$D17,match(I$2,indirect($C17&"!$9:$9"),0))   <- as written in I17  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0.5593975047, J=0.2159576039, K=0.1456687839
    L  =sum(I17:K17)   <- as written in L17  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=0.9210238924
    M  =if(index(indirect($C17&"!$A$1:$Z$99"),match("Project",indirect($C17&"!$A:$A"),0)+D17,match("Total",indirect($C17&"!$9:$9"),0))-L17=0,"OK","Error")   <- as written in M17  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C17&"!$A$1:$Z$99"),match($F17,indirect($C17&"!$A:$A"),0),match("Expansion or extension?",indirect($C17&"!$9:9"),0))   <- as written in N17  (pattern 7 of 8 in this row)
        values: N=N/A
    O  =if(E17="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B17&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B17&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B17&"!A:A"),0)),,match(E17,indirect(B17&"!$b$1:$xxx$1"),0)),"'"&E17&"' not found in CEA"))   <- as written in O17  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=Assess qualitatively
[18] A:B="Helen Keller International" | C="RFMF_HKI" | E="Nigeria" | P="Not time-sensitive–maintain option value"
    D  entered values: D=1
    F  =index(indirect(C18&"!A:A"),match("Project",indirect(C18&"!A:A"),0)+D18)   <- as written in F18  (pattern 1 of 8 in this row)
        values: F=Nigeria - Niger state
    G  =A18&": "&F18   <- as written in G18  (pattern 2 of 8 in this row)
        values: G=Helen Keller International: Nigeria - Ni…
    H  =if(countif(G:G,G18)<>1,"Error","OK")   <- as written in H18  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C18&"!$A$1:$Z$99"),match("Project",indirect($C18&"!$A:$A"),0)+$D18,match(I$2,indirect($C18&"!$9:$9"),0))   <- as written in I18  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=1.016646, K=1.016646
    L  =sum(I18:K18)   <- as written in L18  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=2.033292
    M  =if(index(indirect($C18&"!$A$1:$Z$99"),match("Project",indirect($C18&"!$A:$A"),0)+D18,match("Total",indirect($C18&"!$9:$9"),0))-L18=0,"OK","Error")   <- as written in M18  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C18&"!$A$1:$Z$99"),match($F18,indirect($C18&"!$A:$A"),0),match("Expansion or extension?",indirect($C18&"!$9:9"),0))   <- as written in N18  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E18="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B18&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B18&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B18&"!A:A"),0)),,match(E18,indirect(B18&"!$b$1:$xxx$1"),0)),"'"&E18&"' not found in CEA"))   <- as written in O18  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=25.23301191
[19] A:B="Helen Keller International" | C="RFMF_HKI" | E="Nigeria" | P="Not time-sensitive–maintain option value"
    D  entered values: D=2
    F  =index(indirect(C19&"!A:A"),match("Project",indirect(C19&"!A:A"),0)+D19)   <- as written in F19  (pattern 1 of 8 in this row)
        values: F=Nigeria - Plateau state
    G  =A19&": "&F19   <- as written in G19  (pattern 2 of 8 in this row)
        values: G=Helen Keller International: Nigeria - Pl…
    H  =if(countif(G:G,G19)<>1,"Error","OK")   <- as written in H19  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C19&"!$A$1:$Z$99"),match("Project",indirect($C19&"!$A:$A"),0)+$D19,match(I$2,indirect($C19&"!$9:$9"),0))   <- as written in I19  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0.769566, K=0.769566
    L  =sum(I19:K19)   <- as written in L19  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=1.539132
    M  =if(index(indirect($C19&"!$A$1:$Z$99"),match("Project",indirect($C19&"!$A:$A"),0)+D19,match("Total",indirect($C19&"!$9:$9"),0))-L19=0,"OK","Error")   <- as written in M19  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C19&"!$A$1:$Z$99"),match($F19,indirect($C19&"!$A:$A"),0),match("Expansion or extension?",indirect($C19&"!$9:9"),0))   <- as written in N19  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E19="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B19&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B19&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B19&"!A:A"),0)),,match(E19,indirect(B19&"!$b$1:$xxx$1"),0)),"'"&E19&"' not found in CEA"))   <- as written in O19  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=25.23301191
[20] A:B="Helen Keller International" | C="RFMF_HKI" | E="Nigeria" | P="Not time-sensitive–maintain option value"
    D  entered values: D=3
    F  =index(indirect(C20&"!A:A"),match("Project",indirect(C20&"!A:A"),0)+D20)   <- as written in F20  (pattern 1 of 8 in this row)
        values: F=Nigeria - Akwa Ibom state
    G  =A20&": "&F20   <- as written in G20  (pattern 2 of 8 in this row)
        values: G=Helen Keller International: Nigeria - Ak…
    H  =if(countif(G:G,G20)<>1,"Error","OK")   <- as written in H20  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C20&"!$A$1:$Z$99"),match("Project",indirect($C20&"!$A:$A"),0)+$D20,match(I$2,indirect($C20&"!$9:$9"),0))   <- as written in I20  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=1.008915
    L  =sum(I20:K20)   <- as written in L20  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=1.008915
    M  =if(index(indirect($C20&"!$A$1:$Z$99"),match("Project",indirect($C20&"!$A:$A"),0)+D20,match("Total",indirect($C20&"!$9:$9"),0))-L20=0,"OK","Error")   <- as written in M20  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C20&"!$A$1:$Z$99"),match($F20,indirect($C20&"!$A:$A"),0),match("Expansion or extension?",indirect($C20&"!$9:9"),0))   <- as written in N20  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E20="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B20&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B20&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B20&"!A:A"),0)),,match(E20,indirect(B20&"!$b$1:$xxx$1"),0)),"'"&E20&"' not found in CEA"))   <- as written in O20  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=25.23301191
[21] A:B="Helen Keller International" | C="RFMF_HKI" | E="Nigeria" | P="Not time-sensitive–maintain option value"
    D  entered values: D=4
    F  =index(indirect(C21&"!A:A"),match("Project",indirect(C21&"!A:A"),0)+D21)   <- as written in F21  (pattern 1 of 8 in this row)
        values: F=Nigeria - Adamawa state
    G  =A21&": "&F21   <- as written in G21  (pattern 2 of 8 in this row)
        values: G=Helen Keller International: Nigeria - Ad…
    H  =if(countif(G:G,G21)<>1,"Error","OK")   <- as written in H21  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C21&"!$A$1:$Z$99"),match("Project",indirect($C21&"!$A:$A"),0)+$D21,match(I$2,indirect($C21&"!$9:$9"),0))   <- as written in I21  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=0.780545
    L  =sum(I21:K21)   <- as written in L21  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=0.780545
    M  =if(index(indirect($C21&"!$A$1:$Z$99"),match("Project",indirect($C21&"!$A:$A"),0)+D21,match("Total",indirect($C21&"!$9:$9"),0))-L21=0,"OK","Error")   <- as written in M21  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C21&"!$A$1:$Z$99"),match($F21,indirect($C21&"!$A:$A"),0),match("Expansion or extension?",indirect($C21&"!$9:9"),0))   <- as written in N21  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E21="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B21&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B21&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B21&"!A:A"),0)),,match(E21,indirect(B21&"!$b$1:$xxx$1"),0)),"'"&E21&"' not found in CEA"))   <- as written in O21  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=25.23301191
[22] A="New Incentives" | B="N/A" | C="RFMF_NI" | E="N/A" | F="Scale up in Northern Nigeria" | P="Not time-sensitive–maintain option value"
    D  entered values: D=1
    G  =A22&": "&F22   <- as written in G22  (pattern 1 of 6 in this row)
        values: G=New Incentives: Scale up in Northern Nig…
    H  =if(countif(G:G,G22)<>1,"Error","OK")   <- as written in H22  (pattern 2 of 6 in this row)
        values: H=OK
    I:K  =index(indirect($C22&"!$A$1:$Z$99"),match("Project",indirect($C22&"!$A:$A"),0)+$D22,match(I$2,indirect($C22&"!$9:$9"),0))   <- as written in I22  (pattern 3 of 6 in this row)  fmt "$"#,##0.0
        values: I=0, J=7.898436376, K=8.324401883
    L  =sum(I22:K22)   <- as written in L22  (pattern 4 of 6 in this row)  fmt "$"#,##0.0
        values: L=16.22283826
    M  =if(index(indirect($C22&"!$A$1:$Z$99"),match("Project",indirect($C22&"!$A:$A"),0)+D22,match("Total",indirect($C22&"!$9:$9"),0))-L22=0,"OK","Error")   <- as written in M22  (pattern 5 of 6 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C22&"!$A$1:$Z$99"),match($F22,indirect($C22&"!$A:$A"),0),match("Expansion or extension?",indirect($C22&"!$9:9"),0))   <- as written in N22  (pattern 6 of 6 in this row)
        values: N=Expansion
    O  entered values: O=10.9  fmt #,##0.0
[23] A:B="Malaria Consortium" | C="RFMF_MC" | E="Chad" | P="Lower cost-effectiveness–work out next steps"
    D  entered values: D=1
    F  =index(indirect(C23&"!A:A"),match("Project",indirect(C23&"!A:A"),0)+D23)   <- as written in F23  (pattern 1 of 8 in this row)
        values: F=Expansion in Chad in 2022
    G  =A23&": "&F23   <- as written in G23  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Expansion in Chad in…
    H  =if(countif(G:G,G23)<>1,"Error","OK")   <- as written in H23  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C23&"!$A$1:$Z$99"),match("Project",indirect($C23&"!$A:$A"),0)+$D23,match(I$2,indirect($C23&"!$9:$9"),0))   <- as written in I23  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=-, J=0.6494476932, K=-
    L  =sum(I23:K23)   <- as written in L23  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=0.6494476932
    M  =if(index(indirect($C23&"!$A$1:$Z$99"),match("Project",indirect($C23&"!$A:$A"),0)+D23,match("Total",indirect($C23&"!$9:$9"),0))-L23=0,"OK","Error")   <- as written in M23  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C23&"!$A$1:$Z$99"),match($F23,indirect($C23&"!$A:$A"),0),match("Expansion or extension?",indirect($C23&"!$9:9"),0))   <- as written in N23  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E23="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B23&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B23&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B23&"!A:A"),0)),,match(E23,indirect(B23&"!$b$1:$xxx$1"),0)),"'"&E23&"' not found in CEA"))   <- as written in O23  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=6.873245551
[24] A:B="Malaria Consortium" | C="RFMF_MC" | E="Chad" | P="Lower cost-effectiveness–work out next steps"
    D  entered values: D=3
    F  =index(indirect(C24&"!A:A"),match("Project",indirect(C24&"!A:A"),0)+D24)   <- as written in F24  (pattern 1 of 8 in this row)
        values: F=Maintain 2020 scale in Chad in 2023
    G  =A24&": "&F24   <- as written in G24  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2020 scale …
    H  =if(countif(G:G,G24)<>1,"Error","OK")   <- as written in H24  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C24&"!$A$1:$Z$99"),match("Project",indirect($C24&"!$A:$A"),0)+$D24,match(I$2,indirect($C24&"!$9:$9"),0))   <- as written in I24  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=-, J=-, K=6.662133693
    L  =sum(I24:K24)   <- as written in L24  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=6.662133693
    M  =if(index(indirect($C24&"!$A$1:$Z$99"),match("Project",indirect($C24&"!$A:$A"),0)+D24,match("Total",indirect($C24&"!$9:$9"),0))-L24=0,"OK","Error")   <- as written in M24  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C24&"!$A$1:$Z$99"),match($F24,indirect($C24&"!$A:$A"),0),match("Expansion or extension?",indirect($C24&"!$9:9"),0))   <- as written in N24  (pattern 7 of 8 in this row)
        values: N=Extension
    O  =if(E24="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B24&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B24&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B24&"!A:A"),0)),,match(E24,indirect(B24&"!$b$1:$xxx$1"),0)),"'"&E24&"' not found in CEA"))   <- as written in O24  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=6.873245551
[25] A:B="Malaria Consortium" | C="RFMF_MC" | E="Chad" | P="Lower cost-effectiveness–work out next steps"
    D  entered values: D=7
    F  =index(indirect(C25&"!A:A"),match("Project",indirect(C25&"!A:A"),0)+D25)   <- as written in F25  (pattern 1 of 8 in this row)
        values: F=Maintain 2021 expansion in Chad in 2023
    G  =A25&": "&F25   <- as written in G25  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2021 expans…
    H  =if(countif(G:G,G25)<>1,"Error","OK")   <- as written in H25  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C25&"!$A$1:$Z$99"),match("Project",indirect($C25&"!$A:$A"),0)+$D25,match(I$2,indirect($C25&"!$9:$9"),0))   <- as written in I25  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=-, J=-, K=0.4402435891
    L  =sum(I25:K25)   <- as written in L25  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=0.4402435891
    M  =if(index(indirect($C25&"!$A$1:$Z$99"),match("Project",indirect($C25&"!$A:$A"),0)+D25,match("Total",indirect($C25&"!$9:$9"),0))-L25=0,"OK","Error")   <- as written in M25  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C25&"!$A$1:$Z$99"),match($F25,indirect($C25&"!$A:$A"),0),match("Expansion or extension?",indirect($C25&"!$9:9"),0))   <- as written in N25  (pattern 7 of 8 in this row)
        values: N=Extension of expansion
    O  =if(E25="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B25&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B25&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B25&"!A:A"),0)),,match(E25,indirect(B25&"!$b$1:$xxx$1"),0)),"'"&E25&"' not found in CEA"))   <- as written in O25  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=6.873245551
[26] A:B="Malaria Consortium" | C="RFMF_MC" | E="Chad" | P="Lower cost-effectiveness–work out next steps"
    D  entered values: D=9
    F  =index(indirect(C26&"!A:A"),match("Project",indirect(C26&"!A:A"),0)+D26)   <- as written in F26  (pattern 1 of 8 in this row)
        values: F=Maintain 2022 expansion in Chad in 2023
    G  =A26&": "&F26   <- as written in G26  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2022 expans…
    H  =if(countif(G:G,G26)<>1,"Error","OK")   <- as written in H26  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C26&"!$A$1:$Z$99"),match("Project",indirect($C26&"!$A:$A"),0)+$D26,match(I$2,indirect($C26&"!$9:$9"),0))   <- as written in I26  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=-, J=-, K=0.6623851492
    L  =sum(I26:K26)   <- as written in L26  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=0.6623851492
    M  =if(index(indirect($C26&"!$A$1:$Z$99"),match("Project",indirect($C26&"!$A:$A"),0)+D26,match("Total",indirect($C26&"!$9:$9"),0))-L26=0,"OK","Error")   <- as written in M26  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C26&"!$A$1:$Z$99"),match($F26,indirect($C26&"!$A:$A"),0),match("Expansion or extension?",indirect($C26&"!$9:9"),0))   <- as written in N26  (pattern 7 of 8 in this row)
        values: N=Extension of expansion
    O  =if(E26="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B26&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B26&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B26&"!A:A"),0)),,match(E26,indirect(B26&"!$b$1:$xxx$1"),0)),"'"&E26&"' not found in CEA"))   <- as written in O26  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=6.873245551
[27] A:B="Deworm the World" | C="RFMF_DtW" | E="Lagos, Nigeria" | P="Lower cost-effectiveness–work out next steps"
    D  entered values: D=1
    F  =index(indirect(C27&"!A:A"),match("Project",indirect(C27&"!A:A"),0)+D27)   <- as written in F27  (pattern 1 of 8 in this row)
        values: F=Nigeria, Lagos State, program expansion …
    G  =A27&": "&F27   <- as written in G27  (pattern 2 of 8 in this row)
        values: G=Deworm the World: Nigeria, Lagos State, …
    H  =if(countif(G:G,G27)<>1,"Error","OK")   <- as written in H27  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C27&"!$A$1:$Z$99"),match("Project",indirect($C27&"!$A:$A"),0)+$D27,match(I$2,indirect($C27&"!$9:$9"),0))   <- as written in I27  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=-, J=-, K=0.2694848662
    L  =sum(I27:K27)   <- as written in L27  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=0.2694848662
    M  =if(index(indirect($C27&"!$A$1:$Z$99"),match("Project",indirect($C27&"!$A:$A"),0)+D27,match("Total",indirect($C27&"!$9:$9"),0))-L27=0,"OK","Error")   <- as written in M27  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C27&"!$A$1:$Z$99"),match($F27,indirect($C27&"!$A:$A"),0),match("Expansion or extension?",indirect($C27&"!$9:9"),0))   <- as written in N27  (pattern 7 of 8 in this row)
        values: N=Expansion and extension
    O  =if(E27="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B27&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B27&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B27&"!A:A"),0)),,match(E27,indirect(B27&"!$b$1:$xxx$1"),0)),"'"&E27&"' not found in CEA"))   <- as written in O27  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=5.350531431
[28] A:B="Deworm the World" | C="RFMF_DtW" | E="Pakistan" | P="Lower cost-effectiveness–work out next steps"
    D  entered values: D=2
    F  =index(indirect(C28&"!A:A"),match("Project",indirect(C28&"!A:A"),0)+D28)   <- as written in F28  (pattern 1 of 8 in this row)
        values: F=Pakistan, program extension
    G  =A28&": "&F28   <- as written in G28  (pattern 2 of 8 in this row)
        values: G=Deworm the World: Pakistan, program exte…
    H  =if(countif(G:G,G28)<>1,"Error","OK")   <- as written in H28  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C28&"!$A$1:$Z$99"),match("Project",indirect($C28&"!$A:$A"),0)+$D28,match(I$2,indirect($C28&"!$9:$9"),0))   <- as written in I28  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=-, J=-, K=2.249172092
    L  =sum(I28:K28)   <- as written in L28  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=2.249172092
    M  =if(index(indirect($C28&"!$A$1:$Z$99"),match("Project",indirect($C28&"!$A:$A"),0)+D28,match("Total",indirect($C28&"!$9:$9"),0))-L28=0,"OK","Error")   <- as written in M28  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C28&"!$A$1:$Z$99"),match($F28,indirect($C28&"!$A:$A"),0),match("Expansion or extension?",indirect($C28&"!$9:9"),0))   <- as written in N28  (pattern 7 of 8 in this row)
        values: N=Extension
    O  =if(E28="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B28&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B28&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B28&"!A:A"),0)),,match(E28,indirect(B28&"!$b$1:$xxx$1"),0)),"'"&E28&"' not found in CEA"))   <- as written in O28  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=5.122114167
[29] A:B="GiveDirectly" | C="RFMF_GD" | E="Active" | P="Lower cost-effectiveness"
    D  entered values: D=1
    F  =index(indirect(C29&"!A:A"),match("Project",indirect(C29&"!A:A"),0)+D29)   <- as written in F29  (pattern 1 of 8 in this row)
        values: F=Maintain rolling programs
    G  =A29&": "&F29   <- as written in G29  (pattern 2 of 8 in this row)
        values: G=GiveDirectly: Maintain rolling programs
    H  =if(countif(G:G,G29)<>1,"Error","OK")   <- as written in H29  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C29&"!$A$1:$Z$99"),match("Project",indirect($C29&"!$A:$A"),0)+$D29,match(I$2,indirect($C29&"!$9:$9"),0))   <- as written in I29  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=10.07121759, J=6.689808, K=6.689808
    L  =sum(I29:K29)   <- as written in L29  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=23.45083359
    M  =if(index(indirect($C29&"!$A$1:$Z$99"),match("Project",indirect($C29&"!$A:$A"),0)+D29,match("Total",indirect($C29&"!$9:$9"),0))-L29=0,"OK","Error")   <- as written in M29  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C29&"!$A$1:$Z$99"),match($F29,indirect($C29&"!$A:$A"),0),match("Expansion or extension?",indirect($C29&"!$9:9"),0))   <- as written in N29  (pattern 7 of 8 in this row)
        values: N=Extension
    O  =if(E29="Assess qualitatively","Assess qualitatively",if(E29="N/A (incentive grant)","N/A (incentive grant)",ifna(index(indirect(B29&"!b$"&match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects",indirect(B29&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects",indirect(B29&"!A:A"),0)),,match(E29,indirect(B29&"!$b$1:$xxx$1"),0)),"'"&E29&"' not found in CEA")))   <- as written in O29  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=0.9752
[30] A:B="GiveDirectly" | C="RFMF_GD" | E="Active" | P="Lower cost-effectiveness"
    D  entered values: D=2
    F  =index(indirect(C30&"!A:A"),match("Project",indirect(C30&"!A:A"),0)+D30)   <- as written in F30  (pattern 1 of 8 in this row)
        values: F=Scale rolling programs
    G  =A30&": "&F30   <- as written in G30  (pattern 2 of 8 in this row)
        values: G=GiveDirectly: Scale rolling programs
    H  =if(countif(G:G,G30)<>1,"Error","OK")   <- as written in H30  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C30&"!$A$1:$Z$99"),match("Project",indirect($C30&"!$A:$A"),0)+$D30,match(I$2,indirect($C30&"!$9:$9"),0))   <- as written in I30  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=88, J=117, K=154
    L  =sum(I30:K30)   <- as written in L30  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=359
    M  =if(index(indirect($C30&"!$A$1:$Z$99"),match("Project",indirect($C30&"!$A:$A"),0)+D30,match("Total",indirect($C30&"!$9:$9"),0))-L30=0,"OK","Error")   <- as written in M30  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C30&"!$A$1:$Z$99"),match($F30,indirect($C30&"!$A:$A"),0),match("Expansion or extension?",indirect($C30&"!$9:9"),0))   <- as written in N30  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E30="Assess qualitatively","Assess qualitatively",if(E30="N/A (incentive grant)","N/A (incentive grant)",ifna(index(indirect(B30&"!b$"&match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects",indirect(B30&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects",indirect(B30&"!A:A"),0)),,match(E30,indirect(B30&"!$b$1:$xxx$1"),0)),"'"&E30&"' not found in CEA")))   <- as written in O30  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=0.9752
[31] A:B="GiveDirectly" | C="RFMF_GD" | E="Active" | P="Lower cost-effectiveness"
    D  entered values: D=3
    F  =index(indirect(C31&"!A:A"),match("Project",indirect(C31&"!A:A"),0)+D31)   <- as written in F31  (pattern 1 of 8 in this row)
        values: F=Expand to new countries
    G  =A31&": "&F31   <- as written in G31  (pattern 2 of 8 in this row)
        values: G=GiveDirectly: Expand to new countries
    H  =if(countif(G:G,G31)<>1,"Error","OK")   <- as written in H31  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C31&"!$A$1:$Z$99"),match("Project",indirect($C31&"!$A:$A"),0)+$D31,match(I$2,indirect($C31&"!$9:$9"),0))   <- as written in I31  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=12, J=23, K=38
    L  =sum(I31:K31)   <- as written in L31  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: L=73
    M  =if(index(indirect($C31&"!$A$1:$Z$99"),match("Project",indirect($C31&"!$A:$A"),0)+D31,match("Total",indirect($C31&"!$9:$9"),0))-L31=0,"OK","Error")   <- as written in M31  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: M=OK
    N  =index(indirect($C31&"!$A$1:$Z$99"),match($F31,indirect($C31&"!$A:$A"),0),match("Expansion or extension?",indirect($C31&"!$9:9"),0))   <- as written in N31  (pattern 7 of 8 in this row)
        values: N=Expansion
    O  =if(E31="Assess qualitatively","Assess qualitatively",if(E31="N/A (incentive grant)","N/A (incentive grant)",ifna(index(indirect(B31&"!b$"&match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects",indirect(B31&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects",indirect(B31&"!A:A"),0)),,match(E31,indirect(B31&"!$b$1:$xxx$1"),0)),"'"&E31&"' not found in CEA")))   <- as written in O31  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: O=0.9752
[33] G="Summary by charity"
    I  =I1   <- as written in I33
        values: I=Size of gap (USD Millions)
[34]
    I:L  =I2   <- as written in I34
        values: I=2021, J=2022, K=2023, L=Total
[36] C="RFMF_AMF" | G="Against Malaria Foundation"
    I:L  =sumifs(I$3:I$31,$A$3:$A$31,$G36)   <- as written in I36  fmt "$"#,##0.0
        values: I=0, J=0, K=37.80389109, L=37.80389109
[37] C="RFMF_GD" | G="GiveDirectly"
    I:L  =sumifs(I$3:I$31,$A$3:$A$31,$G37)   <- as written in I37  fmt "$"#,##0.0
        values: I=110.0712176, J=146.689808, K=198.689808, L=455.4508336
[38] C="RFMF_DtW" | G="Deworm the World"
    I:L  =sumifs(I$3:I$31,$A$3:$A$31,$G38)   <- as written in I38  fmt "$"#,##0.0
        values: I=0, J=0, K=2.518656958, L=2.518656958
[39] C="RFMF_SCI" | G="SCI Foundation"
    I:L  =sumifs(I$3:I$31,$A$3:$A$31,$G39)   <- as written in I39  fmt "$"#,##0.0
        values: I=0, J=5.932825688, K=16.95354643, L=22.88637212
[40] C="RFMF_Sightsavers" | G="Sightsavers"
    I:L  =sumifs(I$3:I$31,$A$3:$A$31,$G40)   <- as written in I40  fmt "$"#,##0.0
        values: I=3.482155912, J=1.649483007, K=2.469824023, L=7.601462942
[41] C="RFMF_MC" | G="Malaria Consortium"
    I:L  =sumifs(I$3:I$31,$A$3:$A$31,$G41)   <- as written in I41  fmt "$"#,##0.0
        values: I=0, J=0.6494476932, K=44.08010084, L=44.72954853
[42] C="RFMF_HKI" | G="Helen Keller International"
    I:L  =sumifs(I$3:I$31,$A$3:$A$31,$G42)   <- as written in I42  fmt "$"#,##0.0
        values: I=2.6540488, J=4.125317, K=5.914777, L=12.6941428
[43] G="END Fund" [note]
[44] C="RFMF_NI" | G="New Incentives"
    I:L  =sumifs(I$3:I$31,$A$3:$A$31,$G44)   <- as written in I44  fmt "$"#,##0.0
        values: I=0, J=7.898436376, K=8.324401883, L=16.22283826
[45] G="Standout charities"
[46] G="Total"
    I:L  =sum(I36:I42)   <- as written in I46  fmt "$"#,##0.0
        values: I=116.2074223, J=159.0468814, K=308.4306043, L=583.684908
```
