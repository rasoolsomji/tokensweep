# Source OP grants

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="SMC Grants from Good Ventures Foundation/Open Philantropy"
[2] A="Date of Grant Letter" | B="Donor (blue =GVF)" | C="Amount Granted" | D="Amount grant transferred from Open Phil to UK Bank" | E="Notes"
[3] B="SVCF-electronic transfer to USD account in the UK" | E="2016 Annual Grant from Good Ventures Foundation"
    A  entered values: A=42780  fmt fmt#15
    C:D  entered values: C=5000000, D=4900000  fmt _([$$-409]* #,##0_);_([$$-409]* \(#,##0\);_([$$-409]* "-"??_);_(@_)
[5] B="SVCF-electronic transfer to USD account in the UK" | E="2017 Annual Grant from Good Ventures Foundation"
    A  entered values: A=43076  fmt fmt#15
    C:D  entered values: C=27900000, D=27900000  fmt _([$$-409]* #,##0_);_([$$-409]* \(#,##0\);_([$$-409]* "-"??_);_(@_)
[7] B="SVCF-electronic transfer to USD account in the UK" | E="2018 Annual Grant from Good Ventures Foundation"
    A  entered values: A=43455  fmt fmt#15
    C:D  entered values: C=26600000, D=26600000  fmt _([$$-409]* #,##0_);_([$$-409]* \(#,##0\);_([$$-409]* "-"??_);_(@_)
[9] B="Open Philanthropy Group-electronic transfer to USD account in the UK" | E="2019 Annual grant from Good Ventures Foundation"
    A  entered values: A=43880  fmt fmt#15
    C:D  entered values: C=33926000, D=33926000  fmt _([$$-409]* #,##0_);_([$$-409]* \(#,##0\);_([$$-409]* "-"??_);_(@_)
[11] B="Open Philanthropy Group-electronic transfer to USD account in the UK" | E="2020 Annual grant from Good Ventures Foundation for $27,076,727. The Grant will be made in 2 installments to Grantee by wire transfer as follows: (a) $13,538,378.50 within thirty days of the date of this letter (17 Dec2020), and (b) $13,538,378.50 within thirty days of November 1, 2021"
    A  entered values: A=44182  fmt fmt#15
    C:D  entered values: C=27076757, D=13538378.5  fmt _([$$-409]* #,##0_);_([$$-409]* \(#,##0\);_([$$-409]* "-"??_);_(@_)
[12] B="Open Philanthropy Group from Good Ventures" | E="Additional Good Ventures Foundation grant for $21,942,167.42 USD. Grant will be made in two installments to Grantee by wire transfer as follows: $10,971,083.71 within thirty days of the date of this letter (24 Feb 2021), and $10,971,083.71 within thirty days of the one-year anniversary of the date of this letter."
    A  entered values: A=44250  fmt fmt#15
    C:D  entered values: C=21942167.42, D=10971083.71  fmt _([$$-409]* #,##0_);_([$$-409]* \(#,##0\);_([$$-409]* "-"??_);_(@_)
[15]
    C  entered values: C=-13538378.5  fmt _([$$-409]* #,##0_);_([$$-409]* \(#,##0\);_([$$-409]* "-"??_);_(@_)
    D  =C11/2   <- as written in D15  fmt _-[$$-409]* #,##0.00_ ;_-[$$-409]* \-#,##0.00\ ;_-[$$-409]* "-"??_ ;_-@_ 
        values: D=13538378.5
[16]
    C  entered values: C=-10971083.71  fmt _([$$-409]* #,##0_);_([$$-409]* \(#,##0\);_([$$-409]* "-"??_);_(@_)
    D  =C12/2   <- as written in D16  fmt _-[$$-409]* #,##0.00_ ;_-[$$-409]* \-#,##0.00\ ;_-[$$-409]* "-"??_ ;_-@_ 
        values: D=10971083.71
```
