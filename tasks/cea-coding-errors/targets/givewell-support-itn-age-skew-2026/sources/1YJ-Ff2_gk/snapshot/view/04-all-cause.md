# All cause

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Etiology adjustments" | C="Note: etiology assumptions taken from our New Incentives CEA"
[2] A="Diarrhoea"
    B  entered values: B=0.3  fmt 0%
[3] A="Meningitis"
    B  entered values: B=0.5  fmt 0%
[4] A="LRTI"
    B  entered values: B=0.5  fmt 0%
[6] B="Malaria" | C="Diarrhoea" | D="Measles" | E="VPD"
[7] A="0-1 years"
    B  =SUM('u5 IHME'!H3:H4)/SUM('u5 IHME'!$H$3:$H$6)   <- as written in B7  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3029539034
    C  =SUM('u5 IHME'!H8+'u5 IHME'!H9)/SUM('u5 IHME'!$H$8:$H$11)   <- as written in C7  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.5747170579
    D  =SUM('u5 IHME'!H12:H13)/SUM('u5 IHME'!$H$12:$H$15)   <- as written in D7  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3007043371
    E  =(SUM('u5 IHME'!$H$8:$H$9)*$B$2+SUM('u5 IHME'!$H$12:$H$13)+SUM('u5 IHME'!$H$18:$H$19)+SUM('u5 IHME'!$H$22:$H$23)*$B$3+SUM('u5 IHME'!$H$26:$H$27)+SUM('u5 IHME'!$H$30:$H$31)+SUM('u5 IHME'!$H$34:$H$35)+SUM('u5 IHME'!$H$38:$H$39)*$B$4)/(SUM('u5 IHME'!$H$8:$H$11)*$B$2+SUM('u5 IHME'!$H$12:$H$15)+SUM('u5 IHME'!$H$16:$H$19)+SUM('u5 IHME'!$H$20:$H$23)*$B$3+SUM('u5 IHME'!$H$24:$H$27)+SUM('u5 IHME'!$H$28:$H$31)+SUM('u5 IHME'!$H$32:$H$35)+SUM('u5 IHME'!$H$36:$H$39)*$B$4)   <- as written in E7  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.4344938382
[8] A="1-2 years"
    B  =Malaria!E4   <- as written in B8  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.2196115503
    C  ='u5 IHME'!H10/SUM('u5 IHME'!$H$8:$H$11)   <- as written in C8  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2167261378
    D  ='u5 IHME'!H14/SUM('u5 IHME'!$H$12:$H$15)   <- as written in D8  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3193819882
    E  =('u5 IHME'!$H$10*$B$2+'u5 IHME'!$H$14+'u5 IHME'!$H$17+'u5 IHME'!$H$21*$B$3+'u5 IHME'!$H$25+'u5 IHME'!$H$29+'u5 IHME'!$H$33+'u5 IHME'!$H$37*$B$4)/(SUM('u5 IHME'!$H$8:$H$11)*$B$2+SUM('u5 IHME'!$H$12:$H$15)+SUM('u5 IHME'!$H$16:$H$19)+SUM('u5 IHME'!$H$20:$H$23)*$B$3+SUM('u5 IHME'!$H$24:$H$27)+SUM('u5 IHME'!$H$28:$H$31)+SUM('u5 IHME'!$H$32:$H$35)+SUM('u5 IHME'!$H$36:$H$39)*$B$4)   <- as written in E8  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.2450351035
[9] A="2-3 years"
    B  =Malaria!E5   <- as written in B9  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.2800425371
    C  =('u5 IHME'!H11*0.6)/SUM('u5 IHME'!$H$8:$H$11)   <- as written in C9  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.1251340826
    D  =('u5 IHME'!H15*0.6)/SUM('u5 IHME'!$H$12:$H$15)   <- as written in D9  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.2279482048
    E  =('u5 IHME'!$H$11*0.6*$B$2+'u5 IHME'!$H$15*0.6+'u5 IHME'!$H$16*0.6+'u5 IHME'!$H$20*0.6*$B$3+'u5 IHME'!$H$24*0.6+'u5 IHME'!$H$28*0.6+'u5 IHME'!$H$32*0.6+'u5 IHME'!$H$36*0.6*$B$4)/(SUM('u5 IHME'!$H$8:$H$11)*$B$2+SUM('u5 IHME'!$H$12:$H$15)+SUM('u5 IHME'!$H$16:$H$19)+SUM('u5 IHME'!$H$20:$H$23)*$B$3+SUM('u5 IHME'!$H$24:$H$27)+SUM('u5 IHME'!$H$28:$H$31)+SUM('u5 IHME'!$H$32:$H$35)+SUM('u5 IHME'!$H$36:$H$39)*$B$4)   <- as written in E9  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.192282635
[10] A="3-4 years"
    B  =Malaria!E6   <- as written in B10  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.1866950247
    C  =('u5 IHME'!H12*0.4)/SUM('u5 IHME'!$H$8:$H$11)   <- as written in C10  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0
    D  =('u5 IHME'!H15*0.4)/SUM('u5 IHME'!$H$12:$H$15)   <- as written in D10  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.1519654699
    E  =('u5 IHME'!$H$11*0.4*$B$2+'u5 IHME'!$H$15*0.4+'u5 IHME'!$H$16*0.4+'u5 IHME'!$H$20*0.4*$B$3+'u5 IHME'!$H$24*0.4+'u5 IHME'!$H$28*0.4+'u5 IHME'!$H$32*0.4+'u5 IHME'!$H$36*0.4*$B$4)/(SUM('u5 IHME'!$H$8:$H$11)*$B$2+SUM('u5 IHME'!$H$12:$H$15)+SUM('u5 IHME'!$H$16:$H$19)+SUM('u5 IHME'!$H$20:$H$23)*$B$3+SUM('u5 IHME'!$H$24:$H$27)+SUM('u5 IHME'!$H$28:$H$31)+SUM('u5 IHME'!$H$32:$H$35)+SUM('u5 IHME'!$H$36:$H$39)*$B$4)   <- as written in E10  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1281884233
```
