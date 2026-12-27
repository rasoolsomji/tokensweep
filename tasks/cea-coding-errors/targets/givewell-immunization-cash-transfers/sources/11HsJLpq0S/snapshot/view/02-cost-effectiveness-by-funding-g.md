# Cost-effectiveness by funding g

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Funding gaps" | I="Size of gap (USD Millions)"
[2] A="Charity name" | B="CEA sheet name" [note] | C="Charity RFMF sheet name" [note] | D="Funding gap RFMF ID" [note] | E="Funding gap CEA column name" [note] | F="Funding gap RFMF name (not used in size of gap)" | G="Funding gap description" [note] | H="Duplicate funding gap check" | M="Total" | N="Checksum" | O="Allocation" | P="Remaining room for more funding" | Q="Cost-effectiveness in multiples of cash transfers, including all adjustments" [note] | R="Prioritization of gaps for additional funding (as of the publication date of this CEA)" [note]
    I:L  entered values: I=2021, J=2022, K=2023, L=2024
[3] A:B="Malaria Consortium" | C="RFMF_MC" | E="Burkina Faso" | L="-" | R="Very high cost-effectiveness (>10x) that has been sufficiently vetted"
    D  entered values: D=3
    F  =index(indirect(C3&"!A:A"),match("Project",indirect(C3&"!A:A"),0)+D3)   <- as written in F3  (pattern 1 of 8 in this row)
        values: F=Maintain 2021 expansion in Burkina Faso …
    G  =A3&": "&F3   <- as written in G3  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2021 expans…
    H  =if(countif(G:G,G3)<>1,"Error","OK")   <- as written in H3  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C3&"!$A$1:$Z$99"),match("Project",indirect($C3&"!$A:$A"),0)+$D3,match(I$2,indirect($C3&"!$10:$10"),0))   <- as written in I3  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=0.4532304839
    M  =sum(I3:L3)   <- as written in M3  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=0.4532304839
    N  =if(index(indirect($C3&"!$A$1:$Z$99"),match("Project",indirect($C3&"!$A:$A"),0)+D3,match("Total",indirect($C3&"!$10:$10"),0))-M3=0,"OK","Error")   <- as written in N3  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M3-O3   <- as written in P3  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=0.4532304839
    Q  =if(E3="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B3&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B3&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B3&"!A:A"),0)),,match(E3,indirect(B3&"!$b$1:$xxx$1"),0)),"'"&E3&"' not found in CEA"))   <- as written in Q3  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=14.67810231
    O  EMPTY (no value, no formula)
[4] A="Against Malaria Foundation" | B="AMF" | C="RFMF_AMF" | E="DRC" | L="-" | R="Very high cost-effectiveness (>10x) that has been sufficiently vetted"
    D  entered values: D=1
    F  =index(indirect(C4&"!A:A"),match("Project",indirect(C4&"!A:A"),0)+D4)   <- as written in F4  (pattern 1 of 8 in this row)
        values: F=DRC distributions
    G  =A4&": "&F4   <- as written in G4  (pattern 2 of 8 in this row)
        values: G=Against Malaria Foundation: DRC distribu…
    H  =if(countif(G:G,G4)<>1,"Error","OK")   <- as written in H4  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C4&"!$A$1:$Z$99"),match("Project",indirect($C4&"!$A:$A"),0)+$D4,match(I$2,indirect($C4&"!$11:$11"),0))   <- as written in I4  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=0.913452
    M  =sum(I4:L4)   <- as written in M4  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=0.913452
    N  =if(index(indirect($C4&"!$A$1:$Z$99"),match("Project",indirect($C4&"!$A:$A"),0)+D4,match("Total",indirect($C4&"!$11:$11"),0))-M4=0,"OK","Error")   <- as written in N4  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M4-O4   <- as written in P4  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=0.913452
    Q  =if(E4="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B4&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B4&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B4&"!A:A"),0)),,match(E4,indirect(B4&"!$b$1:$xxx$1"),0)),"'"&E4&"' not found in CEA"))   <- as written in Q4  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=12.71815539
    O  EMPTY (no value, no formula)
[5] A:B="Malaria Consortium" | C="RFMF_MC" | E="Nigeria" | L="-" | R="High cost-effectiveness (8-10x) that has been sufficiently vetted"
    D  entered values: D=5
    F  =index(indirect(C5&"!A:A"),match("Project",indirect(C5&"!A:A"),0)+D5)   <- as written in F5  (pattern 1 of 8 in this row)
        values: F=Maintain 2021 expansion in Nigeria in 20…
    G  =A5&": "&F5   <- as written in G5  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2021 expans…
    H  =if(countif(G:G,G5)<>1,"Error","OK")   <- as written in H5  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C5&"!$A$1:$Z$99"),match("Project",indirect($C5&"!$A:$A"),0)+$D5,match(I$2,indirect($C5&"!$10:$10"),0))   <- as written in I5  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=3.238659826
    M  =sum(I5:L5)   <- as written in M5  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=3.238659826
    N  =if(index(indirect($C5&"!$A$1:$Z$99"),match("Project",indirect($C5&"!$A:$A"),0)+D5,match("Total",indirect($C5&"!$10:$10"),0))-M5=0,"OK","Error")   <- as written in N5  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M5-O5   <- as written in P5  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=3.238659826
    Q  =if(E5="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B5&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B5&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B5&"!A:A"),0)),,match(E5,indirect(B5&"!$b$1:$xxx$1"),0)),"'"&E5&"' not found in CEA"))   <- as written in Q5  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=10.18530797
    O  EMPTY (no value, no formula)
[6] A:B="Malaria Consortium" | C="RFMF_MC" | E="Chad" | L="-" | R="High cost-effectiveness (8-10x) that has been sufficiently vetted"
    D  entered values: D=2
    F  =index(indirect(C6&"!A:A"),match("Project",indirect(C6&"!A:A"),0)+D6)   <- as written in F6  (pattern 1 of 8 in this row)
        values: F=Maintain 2020 scale in Chad in 2023
    G  =A6&": "&F6   <- as written in G6  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2020 scale …
    H  =if(countif(G:G,G6)<>1,"Error","OK")   <- as written in H6  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C6&"!$A$1:$Z$99"),match("Project",indirect($C6&"!$A:$A"),0)+$D6,match(I$2,indirect($C6&"!$10:$10"),0))   <- as written in I6  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=6.662133693
    M  =sum(I6:L6)   <- as written in M6  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=6.662133693
    N  =if(index(indirect($C6&"!$A$1:$Z$99"),match("Project",indirect($C6&"!$A:$A"),0)+D6,match("Total",indirect($C6&"!$10:$10"),0))-M6=0,"OK","Error")   <- as written in N6  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M6-O6   <- as written in P6  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=6.662133693
    Q  =if(E6="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B6&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B6&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B6&"!A:A"),0)),,match(E6,indirect(B6&"!$b$1:$xxx$1"),0)),"'"&E6&"' not found in CEA"))   <- as written in Q6  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=6.232289937
    O  EMPTY (no value, no formula)
[7] A:B="Sightsavers" | C="RFMF_Sightsavers" | E="Chad" | R="Investigation of this funding gap is ongoing"
    D  entered values: D=4
    F  =index(indirect(C7&"!A:A"),match("Project",indirect(C7&"!A:A"),0)+D7)   <- as written in F7  (pattern 1 of 8 in this row)
        values: F=Chad (priority 2)
    G  =A7&": "&F7   <- as written in G7  (pattern 2 of 8 in this row)
        values: G=Sightsavers: Chad (priority 2)
    H  =if(countif(G:G,G7)<>1,"Error","OK")   <- as written in H7  (pattern 3 of 8 in this row)
        values: H=OK
    I:L  =index(indirect($C7&"!$A$1:$Z$99"),match("Project",indirect($C7&"!$A:$A"),0)+$D7,match(I$2,indirect($C7&"!$9:$9"),0))   <- as written in I7  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0.5962914, K=0.2146655068, L=0.5620650924
    M  =sum(I7:L7)   <- as written in M7  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=1.373021999
    N  =if(index(indirect($C7&"!$A$1:$Z$99"),match("Project",indirect($C7&"!$A:$A"),0)+D7,match("Total",indirect($C7&"!$9:$9"),0))-M7=0,"OK","Error")   <- as written in N7  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M7-O7   <- as written in P7  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=1.373021999
    Q  =if(E7="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B7&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B7&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B7&"!A:A"),0)),,match(E7,indirect(B7&"!$b$1:$xxx$1"),0)),"'"&E7&"' not found in CEA"))   <- as written in Q7  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=14.13786223
    O  EMPTY (no value, no formula)
[8] A:B="New Incentives" | C="RFMF_NI" | E="Overall" | F="Scale-up in Northern Nigeria" | L="-" | R="Investigation of this funding gap is ongoing"
    D  entered values: D=1
    G  =A8&": "&F8   <- as written in G8  (pattern 1 of 7 in this row)
        values: G=New Incentives: Scale-up in Northern Nig…
    H  =if(countif(G:G,G8)<>1,"Error","OK")   <- as written in H8  (pattern 2 of 7 in this row)
        values: H=OK
    I:K  =index(indirect($C8&"!$A$1:$Z$99"),match("Project",indirect($C8&"!$A:$A"),0)+$D8,match(I$2,indirect($C8&"!$9:$9"),0))   <- as written in I8  (pattern 3 of 7 in this row)  fmt "$"#,##0.0
        values: I=11.4, J=7.898436376, K=8.324401883
    M  =sum(I8:L8)   <- as written in M8  (pattern 4 of 7 in this row)  fmt "$"#,##0.0
        values: M=27.62283826
    N  =if(index(indirect($C8&"!$A$1:$Z$99"),match("Project",indirect($C8&"!$A:$A"),0)+D8,match("Total",indirect($C8&"!$9:$9"),0))-M8=0,"OK","Error")   <- as written in N8  (pattern 5 of 7 in this row)  fmt #,##0.0
        values: N=OK
    P  =M8-O8   <- as written in P8  (pattern 6 of 7 in this row)  fmt "$"#,##0.0
        values: P=27.62283826
    Q  =if(E8="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B8&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B8&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B8&"!A:A"),0)),,match(E8,indirect(B8&"!$b$1:$xxx$1"),0)),"'"&E8&"' not found in CEA"))   <- as written in Q8  (pattern 7 of 7 in this row)  fmt #,##0.0
        values: Q=10.8436357
    O  EMPTY (no value, no formula)
[9] A:B="SCI Foundation" | C="RFMF_SCI" | E="Overall" | L="-" | R="Investigation of this funding gap is ongoing"
    D  entered values: D=1
    F  =index(indirect(C9&"!A:A"),match("Project",indirect(C9&"!A:A"),0)+D9)   <- as written in F9  (pattern 1 of 8 in this row)
        values: F=Maintenance of 2021 scale
    G  =A9&": "&F9   <- as written in G9  (pattern 2 of 8 in this row)
        values: G=SCI Foundation: Maintenance of 2021 scal…
    H  =if(countif(G:G,G9)<>1,"Error","OK")   <- as written in H9  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C9&"!$A$1:$Z$99"),match("Project",indirect($C9&"!$A:$A"),0)+$D9,match(I$2,indirect($C9&"!$9:$9"),0))   <- as written in I9  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0.02909160767, K=10.12794527
    M  =sum(I9:L9)   <- as written in M9  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=10.15703688
    N  =if(index(indirect($C9&"!$A$1:$Z$99"),match("Project",indirect($C9&"!$A:$A"),0)+D9,match("Total",indirect($C9&"!$9:$9"),0))-M9=0,"OK","Error")   <- as written in N9  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M9-O9   <- as written in P9  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=10.15703688
    Q  =if(E9="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B9&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B9&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B9&"!A:A"),0)),,match(E9,indirect(B9&"!$b$1:$xxx$1"),0)),"'"&E9&"' not found in CEA"))   <- as written in Q9  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=9.88627329
    O  EMPTY (no value, no formula)
[10] A:B="SCI Foundation" | C="RFMF_SCI" | E="Overall" | L="-" | R="Investigation of this funding gap is ongoing"
    D  entered values: D=2
    F  =index(indirect(C10&"!A:A"),match("Project",indirect(C10&"!A:A"),0)+D10)   <- as written in F10  (pattern 1 of 8 in this row)
        values: F=Expansion in 2022
    G  =A10&": "&F10   <- as written in G10  (pattern 2 of 8 in this row)
        values: G=SCI Foundation: Expansion in 2022
    H  =if(countif(G:G,G10)<>1,"Error","OK")   <- as written in H10  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C10&"!$A$1:$Z$99"),match("Project",indirect($C10&"!$A:$A"),0)+$D10,match(I$2,indirect($C10&"!$9:$9"),0))   <- as written in I10  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=5.93282608, K=0
    M  =sum(I10:L10)   <- as written in M10  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=5.93282608
    N  =if(index(indirect($C10&"!$A$1:$Z$99"),match("Project",indirect($C10&"!$A:$A"),0)+D10,match("Total",indirect($C10&"!$9:$9"),0))-M10=0,"OK","Error")   <- as written in N10  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M10-O10   <- as written in P10  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=5.93282608
    Q  =if(E10="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B10&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B10&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B10&"!A:A"),0)),,match(E10,indirect(B10&"!$b$1:$xxx$1"),0)),"'"&E10&"' not found in CEA"))   <- as written in Q10  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=9.88627329
    O  EMPTY (no value, no formula)
[11] A:B="SCI Foundation" | C="RFMF_SCI" | E="Overall" | L="-" | R="Investigation of this funding gap is ongoing"
    D  entered values: D=3
    F  =index(indirect(C11&"!A:A"),match("Project",indirect(C11&"!A:A"),0)+D11)   <- as written in F11  (pattern 1 of 8 in this row)
        values: F=Maintenance of 2022 expansion
    G  =A11&": "&F11   <- as written in G11  (pattern 2 of 8 in this row)
        values: G=SCI Foundation: Maintenance of 2022 expa…
    H  =if(countif(G:G,G11)<>1,"Error","OK")   <- as written in H11  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C11&"!$A$1:$Z$99"),match("Project",indirect($C11&"!$A:$A"),0)+$D11,match(I$2,indirect($C11&"!$9:$9"),0))   <- as written in I11  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=5.327941173
    M  =sum(I11:L11)   <- as written in M11  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=5.327941173
    N  =if(index(indirect($C11&"!$A$1:$Z$99"),match("Project",indirect($C11&"!$A:$A"),0)+D11,match("Total",indirect($C11&"!$9:$9"),0))-M11=0,"OK","Error")   <- as written in N11  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M11-O11   <- as written in P11  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=5.327941173
    Q  =if(E11="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B11&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B11&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B11&"!A:A"),0)),,match(E11,indirect(B11&"!$b$1:$xxx$1"),0)),"'"&E11&"' not found in CEA"))   <- as written in Q11  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=9.88627329
    O  EMPTY (no value, no formula)
[12] A:B="SCI Foundation" | C="RFMF_SCI" | E="Overall" | L="-" | R="Investigation of this funding gap is ongoing"
    D  entered values: D=4
    F  =index(indirect(C12&"!A:A"),match("Project",indirect(C12&"!A:A"),0)+D12)   <- as written in F12  (pattern 1 of 8 in this row)
        values: F=Expansion in 2023
    G  =A12&": "&F12   <- as written in G12  (pattern 2 of 8 in this row)
        values: G=SCI Foundation: Expansion in 2023
    H  =if(countif(G:G,G12)<>1,"Error","OK")   <- as written in H12  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C12&"!$A$1:$Z$99"),match("Project",indirect($C12&"!$A:$A"),0)+$D12,match(I$2,indirect($C12&"!$9:$9"),0))   <- as written in I12  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=1.497659985
    M  =sum(I12:L12)   <- as written in M12  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=1.497659985
    N  =if(index(indirect($C12&"!$A$1:$Z$99"),match("Project",indirect($C12&"!$A:$A"),0)+D12,match("Total",indirect($C12&"!$9:$9"),0))-M12=0,"OK","Error")   <- as written in N12  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M12-O12   <- as written in P12  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=1.497659985
    Q  =if(E12="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B12&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B12&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B12&"!A:A"),0)),,match(E12,indirect(B12&"!$b$1:$xxx$1"),0)),"'"&E12&"' not found in CEA"))   <- as written in Q12  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=9.88627329
    O  EMPTY (no value, no formula)
[13] A:B="Helen Keller International" | C="RFMF_HKI" | E="Kenya" | L="-" | R="Cost-effectiveness estimate is currently relatively low, but investigation of this funding gap is ongoing"
    D  entered values: D=5
    F  =index(indirect(C13&"!A:A"),match("Project",indirect(C13&"!A:A"),0)+D13)   <- as written in F13  (pattern 1 of 8 in this row)
        values: F=Kenya
    G  =A13&": "&F13   <- as written in G13  (pattern 2 of 8 in this row)
        values: G=Helen Keller International: Kenya
    H  =if(countif(G:G,G13)<>1,"Error","OK")   <- as written in H13  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C13&"!$A$1:$Z$99"),match("Project",indirect($C13&"!$A:$A"),0)+$D13,match(I$2,indirect($C13&"!$9:$9"),0))   <- as written in I13  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=1.29613161, J=1.125, K=1.125
    M  =sum(I13:L13)   <- as written in M13  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=3.54613161
    N  =if(index(indirect($C13&"!$A$1:$Z$99"),match("Project",indirect($C13&"!$A:$A"),0)+D13,match("Total",indirect($C13&"!$9:$9"),0))-M13=0,"OK","Error")   <- as written in N13  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M13-O13   <- as written in P13  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=3.54613161
    Q  =if(E13="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B13&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B13&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B13&"!A:A"),0)),,match(E13,indirect(B13&"!$b$1:$xxx$1"),0)),"'"&E13&"' not found in CEA"))   <- as written in Q13  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=7.104552268
    O  EMPTY (no value, no formula)
[14] A:B="Malaria Consortium" | C="RFMF_MC" | E="Chad" | L="-" | R="Cost-effectiveness estimate is currently relatively low, but investigation of this funding gap is ongoing"
    D  entered values: D=4
    F  =index(indirect(C14&"!A:A"),match("Project",indirect(C14&"!A:A"),0)+D14)   <- as written in F14  (pattern 1 of 8 in this row)
        values: F=Maintain 2021 expansion in Chad in 2023
    G  =A14&": "&F14   <- as written in G14  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2021 expans…
    H  =if(countif(G:G,G14)<>1,"Error","OK")   <- as written in H14  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C14&"!$A$1:$Z$99"),match("Project",indirect($C14&"!$A:$A"),0)+$D14,match(I$2,indirect($C14&"!$10:$10"),0))   <- as written in I14  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=0.4402435891
    M  =sum(I14:L14)   <- as written in M14  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=0.4402435891
    N  =if(index(indirect($C14&"!$A$1:$Z$99"),match("Project",indirect($C14&"!$A:$A"),0)+D14,match("Total",indirect($C14&"!$10:$10"),0))-M14=0,"OK","Error")   <- as written in N14  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M14-O14   <- as written in P14  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=0.4402435891
    Q  =if(E14="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B14&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B14&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B14&"!A:A"),0)),,match(E14,indirect(B14&"!$b$1:$xxx$1"),0)),"'"&E14&"' not found in CEA"))   <- as written in Q14  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=6.232289937
    O  EMPTY (no value, no formula)
[15] A:B="Malaria Consortium" | C="RFMF_MC" | E="Chad" | L="-" | R="Cost-effectiveness estimate is currently relatively low, but investigation of this funding gap is ongoing"
    D  entered values: D=1
    F  =index(indirect(C15&"!A:A"),match("Project",indirect(C15&"!A:A"),0)+D15)   <- as written in F15  (pattern 1 of 8 in this row)
        values: F=Expansion in Chad in 2022
    G  =A15&": "&F15   <- as written in G15  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Expansion in Chad in…
    H  =if(countif(G:G,G15)<>1,"Error","OK")   <- as written in H15  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C15&"!$A$1:$Z$99"),match("Project",indirect($C15&"!$A:$A"),0)+$D15,match(I$2,indirect($C15&"!$10:$10"),0))   <- as written in I15  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0.6494476932, K=0
    M  =sum(I15:L15)   <- as written in M15  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=0.6494476932
    N  =if(index(indirect($C15&"!$A$1:$Z$99"),match("Project",indirect($C15&"!$A:$A"),0)+D15,match("Total",indirect($C15&"!$10:$10"),0))-M15=0,"OK","Error")   <- as written in N15  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M15-O15   <- as written in P15  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=0.6494476932
    Q  =if(E15="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B15&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B15&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B15&"!A:A"),0)),,match(E15,indirect(B15&"!$b$1:$xxx$1"),0)),"'"&E15&"' not found in CEA"))   <- as written in Q15  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=6.232289937
    O  EMPTY (no value, no formula)
[16] A:B="Malaria Consortium" | C="RFMF_MC" | E="Chad" | L="-" | R="Cost-effectiveness estimate is currently relatively low, but investigation of this funding gap is ongoing"
    D  entered values: D=6
    F  =index(indirect(C16&"!A:A"),match("Project",indirect(C16&"!A:A"),0)+D16)   <- as written in F16  (pattern 1 of 8 in this row)
        values: F=Maintain 2022 expansion in Chad in 2023
    G  =A16&": "&F16   <- as written in G16  (pattern 2 of 8 in this row)
        values: G=Malaria Consortium: Maintain 2022 expans…
    H  =if(countif(G:G,G16)<>1,"Error","OK")   <- as written in H16  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C16&"!$A$1:$Z$99"),match("Project",indirect($C16&"!$A:$A"),0)+$D16,match(I$2,indirect($C16&"!$10:$10"),0))   <- as written in I16  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=0.6623851492
    M  =sum(I16:L16)   <- as written in M16  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=0.6623851492
    N  =if(index(indirect($C16&"!$A$1:$Z$99"),match("Project",indirect($C16&"!$A:$A"),0)+D16,match("Total",indirect($C16&"!$10:$10"),0))-M16=0,"OK","Error")   <- as written in N16  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M16-O16   <- as written in P16  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=0.6623851492
    Q  =if(E16="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B16&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B16&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B16&"!A:A"),0)),,match(E16,indirect(B16&"!$b$1:$xxx$1"),0)),"'"&E16&"' not found in CEA"))   <- as written in Q16  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=6.232289937
    O  EMPTY (no value, no formula)
[17] A:B="Deworm the World" | C="RFMF_DtW" | E="Lagos, Nigeria" | L="-" | R="Not currently highly prioritized—more cost-effective funding gaps exist"
    D  entered values: D=1
    F  =index(indirect(C17&"!A:A"),match("Project",indirect(C17&"!A:A"),0)+D17)   <- as written in F17  (pattern 1 of 8 in this row)
        values: F=Nigeria, Lagos State, program expansion …
    G  =A17&": "&F17   <- as written in G17  (pattern 2 of 8 in this row)
        values: G=Deworm the World: Nigeria, Lagos State, …
    H  =if(countif(G:G,G17)<>1,"Error","OK")   <- as written in H17  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C17&"!$A$1:$Z$99"),match("Project",indirect($C17&"!$A:$A"),0)+$D17,match(I$2,indirect($C17&"!$9:$9"),0))   <- as written in I17  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=0.2694848662
    M  =sum(I17:L17)   <- as written in M17  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=0.2694848662
    N  =if(index(indirect($C17&"!$A$1:$Z$99"),match("Project",indirect($C17&"!$A:$A"),0)+D17,match("Total",indirect($C17&"!$9:$9"),0))-M17=0,"OK","Error")   <- as written in N17  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M17-O17   <- as written in P17  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=0.2694848662
    Q  =if(E17="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B17&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B17&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B17&"!A:A"),0)),,match(E17,indirect(B17&"!$b$1:$xxx$1"),0)),"'"&E17&"' not found in CEA"))   <- as written in Q17  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=5.350531431
    O  EMPTY (no value, no formula)
[18] A:B="Deworm the World" | C="RFMF_DtW" | E="Pakistan" | L="-" | R="Not currently highly prioritized—more cost-effective funding gaps exist"
    D  entered values: D=2
    F  =index(indirect(C18&"!A:A"),match("Project",indirect(C18&"!A:A"),0)+D18)   <- as written in F18  (pattern 1 of 8 in this row)
        values: F=Pakistan, program extension
    G  =A18&": "&F18   <- as written in G18  (pattern 2 of 8 in this row)
        values: G=Deworm the World: Pakistan, program exte…
    H  =if(countif(G:G,G18)<>1,"Error","OK")   <- as written in H18  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C18&"!$A$1:$Z$99"),match("Project",indirect($C18&"!$A:$A"),0)+$D18,match(I$2,indirect($C18&"!$9:$9"),0))   <- as written in I18  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=2.249172092
    M  =sum(I18:L18)   <- as written in M18  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=2.249172092
    N  =if(index(indirect($C18&"!$A$1:$Z$99"),match("Project",indirect($C18&"!$A:$A"),0)+D18,match("Total",indirect($C18&"!$9:$9"),0))-M18=0,"OK","Error")   <- as written in N18  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M18-O18   <- as written in P18  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=2.249172092
    Q  =if(E18="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B18&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B18&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B18&"!A:A"),0)),,match(E18,indirect(B18&"!$b$1:$xxx$1"),0)),"'"&E18&"' not found in CEA"))   <- as written in Q18  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=5.122114167
    O  EMPTY (no value, no formula)
[19] A:B="Sightsavers" | C="RFMF_Sightsavers" | E="Senegal" | L="-" | R="Cost-effectiveness estimate is currently relatively low, but investigation of this funding gap is ongoing"
    D  entered values: D=1
    F  =index(indirect(C19&"!A:A"),match("Project",indirect(C19&"!A:A"),0)+D19)   <- as written in F19  (pattern 1 of 8 in this row)
        values: F=Senegal
    G  =A19&": "&F19   <- as written in G19  (pattern 2 of 8 in this row)
        values: G=Sightsavers: Senegal
    H  =if(countif(G:G,G19)<>1,"Error","OK")   <- as written in H19  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C19&"!$A$1:$Z$99"),match("Project",indirect($C19&"!$A:$A"),0)+$D19,match(I$2,indirect($C19&"!$9:$9"),0))   <- as written in I19  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0.3381082934, J=0.4335517963, K=0.5211497774
    M  =sum(I19:L19)   <- as written in M19  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=1.292809867
    N  =if(index(indirect($C19&"!$A$1:$Z$99"),match("Project",indirect($C19&"!$A:$A"),0)+D19,match("Total",indirect($C19&"!$9:$9"),0))-M19=0,"OK","Error")   <- as written in N19  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M19-O19   <- as written in P19  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=1.292809867
    Q  =if(E19="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B19&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B19&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B19&"!A:A"),0)),,match(E19,indirect(B19&"!$b$1:$xxx$1"),0)),"'"&E19&"' not found in CEA"))   <- as written in Q19  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=3.509179925
    O  EMPTY (no value, no formula)
[20] A:B="GiveDirectly" | C="RFMF_GD" | E="Overall" | L="-" | R="Not currently highly prioritized—more cost-effective funding gaps exist"
    D  entered values: D=1
    F  =index(indirect(C20&"!A:A"),match("Project",indirect(C20&"!A:A"),0)+D20)   <- as written in F20  (pattern 1 of 8 in this row)
        values: F=Maintain rolling programs
    G  =A20&": "&F20   <- as written in G20  (pattern 2 of 8 in this row)
        values: G=GiveDirectly: Maintain rolling programs
    H  =if(countif(G:G,G20)<>1,"Error","OK")   <- as written in H20  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C20&"!$A$1:$Z$99"),match("Project",indirect($C20&"!$A:$A"),0)+$D20,match(I$2,indirect($C20&"!$9:$9"),0))   <- as written in I20  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=10.07121759, J=6.689808, K=6.689808
    M  =sum(I20:L20)   <- as written in M20  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=23.45083359
    N  =if(index(indirect($C20&"!$A$1:$Z$99"),match("Project",indirect($C20&"!$A:$A"),0)+D20,match("Total",indirect($C20&"!$9:$9"),0))-M20=0,"OK","Error")   <- as written in N20  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M20-O20   <- as written in P20  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=23.45083359
    Q  =if(E20="Assess qualitatively","Assess qualitatively",if(E20="N/A (incentive grant)","N/A (incentive grant)",ifna(index(indirect(B20&"!b$"&match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects",indirect(B20&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects",indirect(B20&"!A:A"),0)),,match(E20,indirect(B20&"!$b$1:$xxx$1"),0)),"'"&E20&"' not found in CEA")))   <- as written in Q20  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=0.9752
    O  EMPTY (no value, no formula)
[21] A:B="GiveDirectly" | C="RFMF_GD" | E="Overall" | L="-" | R="Not currently highly prioritized—more cost-effective funding gaps exist"
    D  entered values: D=2
    F  =index(indirect(C21&"!A:A"),match("Project",indirect(C21&"!A:A"),0)+D21)   <- as written in F21  (pattern 1 of 8 in this row)
        values: F=Scale rolling programs
    G  =A21&": "&F21   <- as written in G21  (pattern 2 of 8 in this row)
        values: G=GiveDirectly: Scale rolling programs
    H  =if(countif(G:G,G21)<>1,"Error","OK")   <- as written in H21  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C21&"!$A$1:$Z$99"),match("Project",indirect($C21&"!$A:$A"),0)+$D21,match(I$2,indirect($C21&"!$9:$9"),0))   <- as written in I21  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=88, J=117, K=154
    M  =sum(I21:L21)   <- as written in M21  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=359
    N  =if(index(indirect($C21&"!$A$1:$Z$99"),match("Project",indirect($C21&"!$A:$A"),0)+D21,match("Total",indirect($C21&"!$9:$9"),0))-M21=0,"OK","Error")   <- as written in N21  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M21-O21   <- as written in P21  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=359
    Q  =if(E21="Assess qualitatively","Assess qualitatively",if(E21="N/A (incentive grant)","N/A (incentive grant)",ifna(index(indirect(B21&"!b$"&match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects",indirect(B21&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects",indirect(B21&"!A:A"),0)),,match(E21,indirect(B21&"!$b$1:$xxx$1"),0)),"'"&E21&"' not found in CEA")))   <- as written in Q21  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=0.9752
    O  EMPTY (no value, no formula)
[22] A:B="GiveDirectly" | C="RFMF_GD" | E="Overall" | L="-" | R="Not currently highly prioritized—more cost-effective funding gaps exist"
    D  entered values: D=3
    F  =index(indirect(C22&"!A:A"),match("Project",indirect(C22&"!A:A"),0)+D22)   <- as written in F22  (pattern 1 of 8 in this row)
        values: F=Expand to new countries
    G  =A22&": "&F22   <- as written in G22  (pattern 2 of 8 in this row)
        values: G=GiveDirectly: Expand to new countries
    H  =if(countif(G:G,G22)<>1,"Error","OK")   <- as written in H22  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C22&"!$A$1:$Z$99"),match("Project",indirect($C22&"!$A:$A"),0)+$D22,match(I$2,indirect($C22&"!$9:$9"),0))   <- as written in I22  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=12, J=23, K=38
    M  =sum(I22:L22)   <- as written in M22  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=73
    N  =if(index(indirect($C22&"!$A$1:$Z$99"),match("Project",indirect($C22&"!$A:$A"),0)+D22,match("Total",indirect($C22&"!$9:$9"),0))-M22=0,"OK","Error")   <- as written in N22  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M22-O22   <- as written in P22  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=73
    Q  =if(E22="Assess qualitatively","Assess qualitatively",if(E22="N/A (incentive grant)","N/A (incentive grant)",ifna(index(indirect(B22&"!b$"&match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects",indirect(B22&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects",indirect(B22&"!A:A"),0)),,match(E22,indirect(B22&"!$b$1:$xxx$1"),0)),"'"&E22&"' not found in CEA")))   <- as written in Q22  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=0.9752
    O  EMPTY (no value, no formula)
[23] A:B="Sightsavers" | C="RFMF_Sightsavers" | E="assess qualitatively" | L="-" | R="Investigation of this funding gap is ongoing"
    D  entered values: D=2
    F  =index(indirect(C23&"!A:A"),match("Project",indirect(C23&"!A:A"),0)+D23)   <- as written in F23  (pattern 1 of 8 in this row)
        values: F=Nigeria impact assessment surveys
    G  =A23&": "&F23   <- as written in G23  (pattern 2 of 8 in this row)
        values: G=Sightsavers: Nigeria impact assessment s…
    H  =if(countif(G:G,G23)<>1,"Error","OK")   <- as written in H23  (pattern 3 of 8 in this row)
        values: H=OK
    I:K  =index(indirect($C23&"!$A$1:$Z$99"),match("Project",indirect($C23&"!$A:$A"),0)+$D23,match(I$2,indirect($C23&"!$9:$9"),0))   <- as written in I23  (pattern 4 of 8 in this row)  fmt "$"#,##0.0
        values: I=0.5593975047, J=0.2159576039, K=0.1456687839
    M  =sum(I23:L23)   <- as written in M23  (pattern 5 of 8 in this row)  fmt "$"#,##0.0
        values: M=0.9210238924
    N  =if(index(indirect($C23&"!$A$1:$Z$99"),match("Project",indirect($C23&"!$A:$A"),0)+D23,match("Total",indirect($C23&"!$9:$9"),0))-M23=0,"OK","Error")   <- as written in N23  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: N=OK
    P  =M23-O23   <- as written in P23  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: P=0.9210238924
    Q  =if(E23="Assess qualitatively","Assess qualitatively",ifna(index(indirect(B23&"!b$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B23&"!A:A"),0)&":$xxx$"&match("Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging",indirect(B23&"!A:A"),0)),,match(E23,indirect(B23&"!$b$1:$xxx$1"),0)),"'"&E23&"' not found in CEA"))   <- as written in Q23  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=Assess qualitatively
    O  EMPTY (no value, no formula)
[25] G="Summary by charity"
    I  =I1   <- as written in I25
        values: I=Size of gap (USD Millions)
[26] P="Remaining room for more funding"
    I:K,M  =I2   <- as written in I26
        values: I=2021, J=2022, K=2023, M=Total
    L  EMPTY (no value, no formula)
[28] C="RFMF_AMF" | G="Against Malaria Foundation"
    I:K,M,O  =sumifs(I$4:I$23,$A$4:$A$23,$G28)   <- as written in I28  (pattern 1 of 3 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=0.913452, M=0.913452, O=0
    P  =iferror(M28-O28,"N/A")   <- as written in P28  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: P=0.913452
    Q  =if(index(indirect($C28&"!$A$1:$Z$99"),match("Total funding gap",indirect($C28&"!$A:$A"),0),match("total",indirect($C28&"!$11:$11"),0))=M28,"OK","Error")   <- as written in Q28  (pattern 3 of 3 in this row)  fmt 0.0
        values: Q=OK
    L,N  EMPTY (no value, no formula)
[29] C="RFMF_GD" | G="GiveDirectly"
    I:K,M,O  =sumifs(I$4:I$23,$A$4:$A$23,$G29)   <- as written in I29  (pattern 1 of 3 in this row)  fmt "$"#,##0.0
        values: I=110.0712176, J=146.689808, K=198.689808, M=455.4508336, O=0
    P  =iferror(M29-O29,"N/A")   <- as written in P29  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: P=455.4508336
    Q  =if(index(indirect($C29&"!$A$1:$Z$99"),match("Total funding gap",indirect($C29&"!$A:$A"),0),match("total",indirect($C29&"!$9:$9"),0))=M29,"OK","Error")   <- as written in Q29  (pattern 3 of 3 in this row)  fmt 0.0
        values: Q=OK
    L,N  EMPTY (no value, no formula)
[30] C="RFMF_DtW" | G="Deworm the World"
    I:K,M,O  =sumifs(I$4:I$23,$A$4:$A$23,$G30)   <- as written in I30  (pattern 1 of 3 in this row)  fmt "$"#,##0.0
        values: I=0, J=0, K=2.518656958, M=2.518656958, O=0
    P  =iferror(M30-O30,"N/A")   <- as written in P30  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: P=2.518656958
    Q  =if(index(indirect($C30&"!$A$1:$Z$99"),match("Total funding gap",indirect($C30&"!$A:$A"),0),match("total",indirect($C30&"!$9:$9"),0))=M30,"OK","Error")   <- as written in Q30  (pattern 3 of 3 in this row)  fmt 0.0
        values: Q=OK
    L,N  EMPTY (no value, no formula)
[31] C="RFMF_SCI" | G="SCI Foundation"
    I:K,M,O  =sumifs(I$4:I$23,$A$4:$A$23,$G31)   <- as written in I31  (pattern 1 of 3 in this row)  fmt "$"#,##0.0
        values: I=0, J=5.961917688, K=16.95354643, M=22.91546412, O=0
    P  =iferror(M31-O31,"N/A")   <- as written in P31  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: P=22.91546412
    Q  =if(index(indirect($C31&"!$A$1:$Z$99"),match("Total funding gap",indirect($C31&"!$A:$A"),0),match("total",indirect($C31&"!$9:$9"),0))=M31,"OK","Error")   <- as written in Q31  (pattern 3 of 3 in this row)  fmt 0.0
        values: Q=OK
    L,N  EMPTY (no value, no formula)
[32] C="RFMF_Sightsavers" | G="Sightsavers"
    I:K,M,O  =sumifs(I$4:I$23,$A$4:$A$23,$G32)   <- as written in I32  (pattern 1 of 3 in this row)  fmt "$"#,##0.0
        values: I=0.8975057981, J=1.2458008, K=0.8814840681, M=3.586855759, O=0
    P  =iferror(M32-O32,"N/A")   <- as written in P32  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: P=3.586855759
    Q  =if(index(indirect($C32&"!$A$1:$Z$99"),match("Total funding gap",indirect($C32&"!$A:$A"),0),match("total",indirect($C32&"!$9:$9"),0))=M32,"OK","Error")   <- as written in Q32  (pattern 3 of 3 in this row)  fmt 0.0
        values: Q=OK
    L,N  EMPTY (no value, no formula)
[33] C="RFMF_MC" | G="Malaria Consortium"
    I:K,M  =sumifs(I$3:I$23,$A$3:$A$23,$G33)   <- as written in I33  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: I=0, J=0.6494476932, K=11.45665274, M=12.10610043
    O  =sumifs(O$4:O$23,$A$4:$A$23,$G33)   <- as written in O33  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: O=0
    P  =iferror(M33-O33,"N/A")   <- as written in P33  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: P=12.10610043
    Q  =if(index(indirect($C33&"!$A$1:$Z$99"),match("Total funding gap",indirect($C33&"!$A:$A"),0),match("total",indirect($C33&"!$10:$10"),0))=M33,"OK","Error")   <- as written in Q33  (pattern 4 of 4 in this row)  fmt 0.0
        values: Q=OK
    L,N  EMPTY (no value, no formula)
[34] C="RFMF_HKI" | G="Helen Keller International"
    I:K,M,O  =sumifs(I$4:I$23,$A$4:$A$23,$G34)   <- as written in I34  (pattern 1 of 3 in this row)  fmt "$"#,##0.0
        values: I=1.29613161, J=1.125, K=1.125, M=3.54613161, O=0
    P  =iferror(M34-O34,"N/A")   <- as written in P34  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: P=3.54613161
    Q  =if(index(indirect($C34&"!$A$1:$Z$99"),match("Total funding gap",indirect($C34&"!$A:$A"),0),match("total",indirect($C34&"!$9:$9"),0))=M34,"OK","Error")   <- as written in Q34  (pattern 3 of 3 in this row)  fmt 0.0
        values: Q=OK
    L,N  EMPTY (no value, no formula)
[35] G="END Fund" [note]
    O  =sumifs(O$7:O$18,$A$7:$A$18,$G35)   <- as written in O35  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: O=0
    Q  =P35   <- as written in Q35  (pattern 2 of 2 in this row)  fmt 0.0
        values: Q=
[36] C="RFMF_NI" | G="New Incentives"
    I:K,M  =sumifs(I$4:I$23,$A$4:$A$23,$G36)   <- as written in I36  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: I=11.4, J=7.898436376, K=8.324401883, M=27.62283826
    O  =sumifs(O$7:O$18,$A$7:$A$18,$G36)   <- as written in O36  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: O=0
    P  =iferror(M36-O36,"N/A")   <- as written in P36  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: P=27.62283826
    Q  =if(index(indirect($C36&"!$A$1:$Z$99"),match("Total funding gap",indirect($C36&"!$A:$A"),0),match("total",indirect($C36&"!$9:$9"),0))=M36,"OK","Error")   <- as written in Q36  (pattern 4 of 4 in this row)  fmt 0.0
        values: Q=OK
    L,N  EMPTY (no value, no formula)
[37] G="Standout charities"
    O  =sumifs(O$7:O$18,$A$7:$A$18,$G37)   <- as written in O37  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: O=0
    Q  =P37   <- as written in Q37  (pattern 2 of 2 in this row)  fmt 0.0
        values: Q=
[38] G="Total"
    I:K,M,P  =sum(I28:I36)   <- as written in I38  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: I=123.664855, J=163.5704106, K=240.8630021, M=528.6603327, P=528.6603327
    O  =sum(O28:O37)   <- as written in O38  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: O=0
    L,N  EMPTY (no value, no formula)
```
