# Misc calcs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="India: EvAc best guess sense check - further calcs"
[2] A="Syphilis"
[3] A="Coverage with EvAc, Y1" | C="GiveWell, CEA of Evidence Action technical assistance to Liberia for syphilis screening and treatment, 2022 Row "Percent of ANC attendees who are screened for syphilis - intervention", Column "2021""
    B  entered values: B=0.24  fmt 0%
[4] A="Coverage with EvAc, Y5" | C="GiveWell, CEA of Evidence Action technical assistance to Liberia for syphilis screening and treatment, 2022 Row "Percent of ANC attendees who are screened for syphilis - intervention", Column "2025""
    B  entered values: B=0.71  fmt 0%
[5] A="Percentage point increase in coverage per year with EvAc" | C="Calc"
    B  =(B4-B3)/4   <- as written in B5  fmt 0.00%
        values: B=0.1175
[6] A="Coverage without EvAc, Y1" | C="GiveWell, CEA of Evidence Action technical assistance to Liberia for syphilis screening and treatment, 2022 Row "Percent of ANC attendees who are screened for syphilis - counterfactual," Column "2021""
    B  entered values: B=0.12  fmt 0.00%
[7] A="Coverage without EvAc, Y10" | C="GiveWell, CEA of Evidence Action technical assistance to Liberia for syphilis screening and treatment, 2022 Row "Percent of ANC attendees who are screened for syphilis - counterfactual," Column "2030""
    B  entered values: B=0.71  fmt 0.00%
[8] A="Percentage point increase in coverage per year without EvAc" | C="Calc"
    B  =(B7-B6)/9   <- as written in B8  fmt 0.00%
        values: B=0.06555555556
[10] A="Conversations with Indian government officials"
[11] B="Percentage point increase in coverage per year with EvAc" | C="Percentage point increase in coverage per year without EvAc" | D="Source"
[12] D="Indian government official, conversation with GiveWell, April 14, 2022 (unpublished)" [note]
    B  entered values: B=0.125  fmt 0.00%
    C  entered values: C=0.03  fmt 0%
[13] D="Indian government official, conversation with GiveWell, April 15, 2022 (unpublished)" [note]
    B:C  entered values: B=0.16, C=0.09  fmt 0%
[14] D="Indian government official, conversation with GiveWell, April 18, 2022 (unpublished)" [note]
    B:C  entered values: B=0.18, C=0.03  fmt 0%
[15] D="Indian government official, conversation with GiveWell, April 20, 2022 (unpublished)" [note]
    B  entered values: B=0.11  fmt 0%
    C  entered values: C=0
[16] A="Average"
    B  entered values: B=0.146  fmt 0.00%
    C  =AVERAGE(C12:C15)   <- as written in C16  fmt 0%
        values: C=0.0375
[18] A="Benefit coming from after the end of the program: comparison across IFA, IPTi and Syphilis"
[19] B="IFA" | C="Syphilis"
[20] A="% benefit coming from after the end of the program"
    B  =(sum('Cost and RFMF'!I23:K23)*'Cost and RFMF'!B35+sum('Cost and RFMF'!I24:K24)*'Cost and RFMF'!B36+sum('Cost and RFMF'!I25:K25)*'Cost and RFMF'!B37)/'Cost and RFMF'!B41   <- as written in B20  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2428734744
    C  =B38   <- as written in C20  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3007516497
[22] A="Syphilis: source: GiveWell, CEA of Evidence Action technical assistance to Liberia for syphilis screening and treatment, 2022"
[23] A="Present value of impact for first ten years of benefits"
    B:K  entered values: B=2021, C=2022, D=2023, E=2024, F=2025, G=2026, H=2027, I=2028, J=2029, K=2030
[24] A="Stillbirths and miscarriages averted due to treatment"
    B:K  entered values: B=69, C=173, D=378, E=404, F=431, G=418, H=327, I=156, J=160, K=163
[25] A="Neonatal deaths averted due to treatment"
    B:K  entered values: B=32, C=81, D=177, E=189, F=202, G=196, H=153, I=73, J=75, K=76
[26] A="Congenital syphilis averted due to treatment"
    B:K  entered values: B=81, C=203, D=445, E=476, F=508, G=492, H=385, I=184, J=188, K=192
[27] A="Low birth weights averted due to treatment"
    B:K  entered values: B=25, C=64, D=140, E=149, F=159, G=154, H=121, I=58, J=59, K=60
[29] A="Value: sources: GiveWell, CEA of Evidence Action technical assistance to Liberia for syphilis screening and treatment, 2022"
[30] A="Units of value - averting combination of stillbirth and miscarriage"
    B  entered values: B=21
[31] A="Units of value - averting neonatal death"
    B  entered values: B=84
[32] A="Units of value - averting congenital syphilis"
    B  entered values: B=10
[33] A="Units of value - averting low birth weight"
    B  entered values: B=3
[35] A="Present value of impact for first ten years of benefits, units of value" | L="Calc"
    B:K  =SUMPRODUCT(B24:B27,$B$30:$B$33)   <- as written in B35
        values: B=5022, C=12659, D=27676, E=29567, F=31576, G=30624, H=23932, I=11422, J=11717, K=11907
[36] A="Total costs to EvAc" | L="GiveWell, CEA of Evidence Action technical assistance to Liberia for syphilis screening and treatment, 2022"
    B:K  entered values: B=782921, C=1168751, D=761639, E=540741, F=640290, G=0, H=0, I=0, J=0, K=0  fmt "$"#,##0
[37] A="Last year of funding"
    B  =5+sum(G36:K36)/average(B36:F36)   <- as written in B37  fmt 0
        values: B=5
[38] A="% benefit coming from after the end of the program"
    B  =sum(H35:K35)/sum(B35:K35)   <- as written in B38  fmt 0.00%
        values: B=0.3007516497
[40] A="Anemia morbidity sense check"
[41] A="Yearly percentage point increase in coverage from baseline with IFA, assuming EVAc best guess"
    B  ='Coverage increase guess'!B3   <- as written in B41  fmt 0.0%
        values: B=0.07
[42] A="Annual % decrease in anemia/year assuming EVAc best guess" | C="Calc"
    B  =B41*(1-'IFA supplementation India'!B6)*'IFA supplementation India'!$B$8*'IFA supplementation India'!$B$7   <- as written in B42  fmt 0.0%
        values: B=0.039816
[43] A="Annual % decrease in anemia/year, average of 3 large drops in the last 30 years" | C="See note" [note]
    B  =average(3.6%,3.2%,4.8%)   <- as written in B43  fmt 0.0%
        values: B=0.03866666667
[45] A="Discount for improvement in anemia rates thanks to iron fortification"
[46] A="% additional decrease in anemia among districts that received Public Distribution System (PDS) iron fortification vs districts that did not receive the intervention" | C=""This initiative builds on the centrally sponsored pilot scheme, "Fortification of Rice and its Distribution under Public Distribution System," which was implemented from 2019 for a period of three years. Eleven states (Andhra Pradesh, Gujarat, Maharashtra, Tamil Nadu, Chhattisgarh, Uttar Pradesh, Odisha, Telangana, Madhya Pradesh, Uttarakhand and Jharkhand) successfully distributed fortified rice…"
    B  =((59-30)/59)-((58-51)/58)   <- as written in B46  fmt 0%
        values: B=0.3708357686
[47] A="Population targeted by PDS" | C=""The introduction of the NFSA in 2013 was a constructive step towards strengthening the PDS. Representing a shift from a traditional welfare approach, to an approach underpinned by the acceptance of the human right to food and adequate nutrition, the NFSA formalises the aim of the PDS to provide subsidised food grains to over 800 million people, or approximately two thirds of India’s population." …"
    B  =2/3   <- as written in B47  fmt 0%
        values: B=0.6666666667
[48] A="Discount for challenges in national scale up" | C="Rough guess"
    B  entered values: B=0.7  fmt 0%
[49]
    B  =B46*B47*B48   <- as written in B49  fmt 0%
        values: B=0.173056692
```
