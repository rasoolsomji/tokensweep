# US BLLs historical

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: U.S. EPA, America's Children and the Environment, Appendix A: Data tables on lead biomonitoring 2019" [note]
[3] B="Start year"
    C:N  entered values: C=1976, D=1988, E=1991, F=1999, G=2001, H=2003, I=2005, J=2007, K=2009, L=2011, M=2013, N=2015
[4] B="End year"
    C:N  entered values: C=1980, D=1991, E=1994, F=2000, G=2002, H=2004, I=2006, J=2008, K=2010, L=2012, M=2014, N=2016
[5] B="Average year"
    C:N  =average(C3:C4)   <- as written in C5
        values: C=1978, D=1989.5, E=1992.5, F=1999.5, G=2001.5, H=2003.5, I=2005.5, J=2007.5, K=2009.5, L=2011.5, M=2013.5, N=2015.5
[7] B="Median BLL (µg/dL)"
    C:N  entered values: C=15, D=3.5, E=2.6, F=2.2, G=1.6, H=1.6, I=1.4, J=1.4, K=1.2, L=1, M=0.7, N=0.7
[9] B="Number of years since last measurement"
    D:N  =D5-C5   <- as written in D9
        values: D=11.5, E=3, F=7, G=2, H=2, I=2, J=2, K=2, L=2, M=2, N=2
[10] B="Absolute reduction in median BLL since last measurement (µg/dL)"
    D:N  =D7-C7   <- as written in D10
        values: D=-11.5, E=-0.9, F=-0.4, G=-0.6, H=0, I=-0.2, J=0, K=-0.2, L=-0.2, M=-0.3, N=0
[11] B="Absolute reduction in median BLL per year since last measurement (µg/dL)"
    D:N  =D10/D9   <- as written in D11  fmt #,##0.00
        values: D=-1, E=-0.3, F=-0.05714285714, G=-0.3, H=0, I=-0.1, J=0, K=-0.1, L=-0.1, M=-0.15, N=0
[12] B="% reduction in median BLL since last measurement"
    D:N  =1-D7/C7   <- as written in D12  fmt 0%
        values: D=0.7666666667, E=0.2571428571, F=0.1538461538, G=0.2727272727, H=0, I=0.125, J=0, K=0.1428571429, L=0.1666666667, M=0.3, N=0
[13] B="Compound annual growth rate (CAGR)" [note]
    D:N  =(D7/C7)^(1/D9)-1   <- as written in D13  fmt 0%
        values: D=-0.1188670143, E=-0.09433322731, F=-0.0235823551, G=-0.1471971346, H=0, I=-0.06458565331, J=0, K=-0.07417990023, L=-0.08712907082, M=-0.1633399735, N=0
[15] C="1978-2016"
[16] B="Number of years since last measurement"
    C  =N5-C5   <- as written in C16
        values: C=37.5
[17] B="Absolute reduction in median BLL since last measurement (µg/dL)"
    C  =N7-C7   <- as written in C17
        values: C=-14.3
[18] B="Absolute reduction in median BLL per year since last measurement (µg/dL)"
    C  =C17/C16   <- as written in C18  fmt #,##0.0
        values: C=-0.3813333333
[19] B="CAGR" [note]
    C  =(N7/C7)^(1/C16)-1   <- as written in C19  fmt 0%
        values: C=-0.07847558177
[21] C="1990-2016"
[22] B="Number of years since last measurement"
    C  =N5-D5   <- as written in C22
        values: C=26
[23] B="Absolute reduction in median BLL since last measurement (µg/dL)"
    C  =N7-D7   <- as written in C23
        values: C=-2.8
[24] B="Absolute reduction in median BLL per year since last measurement (µg/dL)"
    C  =C23/C22   <- as written in C24  fmt #,##0.0
        values: C=-0.1076923077
[25] B="CAGR" [note]
    C  =(N7/D7)^(1/C16)-1   <- as written in C25  fmt 0%
        values: C=-0.04201038784
```
