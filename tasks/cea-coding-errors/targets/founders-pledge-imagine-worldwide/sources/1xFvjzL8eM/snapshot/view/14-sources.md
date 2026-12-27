# Sources

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Sources Sheet"
[2] A="Name" | B="Link" [note] | C="Notes"
[3] A="AMF ITN alternative funders adjustment spreadsheet" | B="https://docs.google.com/spreadsheets/d/14k7XhbrDA_7Ponj_jdeI3HVXohwtYYworwYNCPWlgeI/edit?usp=sharing"
[4] A="AMF distribution data" | C="Click on a specific distribution to see the documentation for it"
    B  =HYPERLINK("https://www.againstmalaria.com/Distributions.aspx","https://www.againstmalaria.com/Distributions.aspx")   <- as written in B4
        values: B=https://www.againstmalaria.com/Distribut…
[5] A="AMF review"
    B  =HYPERLINK("http://www.givewell.org/international/top-charities/AMF","http://www.givewell.org/international/top-charities/AMF")   <- as written in B5
        values: B=http://www.givewell.org/international/to…
[6] A="Baird et al. 2016" | B="https://academic.oup.com/qje/article/131/4/1637/2468871/Worms-at-Work-Long-run-Impacts-of-a-Child-Health"
[7] A="Blattman et al 2013"
    B  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/Blattman%20et%20al%202013.pdf","http://www.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/Blattman%20et%20al%202013.pdf")   <- as written in B7
        values: B=http://www.givewell.org/files/DWDA%20200…
[8] A="Blattman, Fiala, and Martinez 2013"
    B  =HYPERLINK("http://papers.ssrn.com/sol3/papers.cfm?abstract_id=2268552","http://papers.ssrn.com/sol3/papers.cfm?abstract_id=2268552")   <- as written in B8
        values: B=http://papers.ssrn.com/sol3/papers.cfm?a…
[9] A="Burden of Road Injuries in Sub-Saharan Africa (Bhalla et al. 2014)" | B="http://pubdocs.worldbank.org/en/356861434469785833/Road-Safety-Burden-of-Injuries-in-Africa.pdf"
[10] A="Carniero et al. 2010" | B="http://journals.plos.org/plosone/article?id=10.1371/journal.pone.0008988"
[11] A="Croke 2014" | B="http://files.givewell.org/files/DWDA%202009/Interventions/Deworming/Croke%202014.pdf"
[12] A="Croke et al. 2016" | B="https://web.archive.org/web/20161130160211/http://emiguel.econ.berkeley.edu/assets/miguel_research/77/worms_v93.pdf"
[13] A="David Roodman's "How thin the reed? Generalizing from 'Worms at Work'"" | B="http://blog.givewell.org/2017/01/04/how-thin-the-reed-generalizing-from-worms-at-work/"
[14] A="David Roodman's "Why I mostly believe in Worms"" | B="http://blog.givewell.org/2016/12/06/why-i-mostly-believe-in-worms/"
[15] A="DCP2 Spreadsheet"
    B  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/Interventions/Deworming/Cost-effectiveness_for_deworming.xls","http://www.givewell.org/files/DWDA 2009/Interventions/Deworming/Cost-effectiveness_for_deworming.xls")   <- as written in B15
        values: B=http://www.givewell.org/files/DWDA 2009/…
[16] A="de Mel, McKenzie, and Woodruff"
    B  =HYPERLINK("http://qje.oxfordjournals.org/content/123/4/1329.short","http://qje.oxfordjournals.org/content/123/4/1329.short")   <- as written in B16
        values: B=http://qje.oxfordjournals.org/content/12…
[17] A="Deworm the World review"
    B  =HYPERLINK("http://www.givewell.org/international/top-charities/deworm-world-initiative","http://www.givewell.org/international/top-charities/deworm-world-initiative")   <- as written in B17
        values: B=http://www.givewell.org/international/to…
[18] A="DHS and MIS reports" | B="http://dhsprogram.com/publications/index.cfm"
[19] A="Discussion of Croke 2014"
    B  =HYPERLINK("http://blog.givewell.org/2014/10/03/a-promising-study-on-the-long-term-effects-of-deworming/","http://blog.givewell.org/2014/10/03/a-promising-study-on-the-long-term-effects-of-deworming/")   <- as written in B19
        values: B=http://blog.givewell.org/2014/10/03/a-pr…
[20] A="Fafchamps et al. (2011)"
    B  =HYPERLINK("http://www.ipc.umich.edu/mckenzie-ghana-edts-11-18-2010.pdf","http://www.ipc.umich.edu/mckenzie-ghana-edts-11-18-2010.pdf")   <- as written in B20
        values: B=http://www.ipc.umich.edu/mckenzie-ghana-…
[21] A="Fiona Fleming, email to GiveWell, November 2, 2016" | B="Unpublished"
[22] A="Fiona Fleming, email to GiveWell, November 7, 2016" | B="Unpublished"
[23] A="GiveDirectly review"
    B  =HYPERLINK("http://www.givewell.org/international/top-charities/give-directly","http://www.givewell.org/international/top-charities/give-directly")   <- as written in B23
        values: B=http://www.givewell.org/international/to…
[24] A="GiveWell analysis of AMF costs per net" | B="https://docs.google.com/a/givewell.org/spreadsheets/d/1HmD1SvfgMlXHke_-OXd8OMvnQ_ZQLr0tNXb6DjCFl3Y/edit?usp=sharing"
[25] A="GiveWell analysis of Deworm the World cost per treatment" | B="https://docs.google.com/spreadsheets/d/1WlgHVppb4yxyw_5jrntr_xci6kzNZRX50Yssfu9AvH0/edit#gid=0"
[26] A="GiveWell analysis of SCI's cost per treatment"
    B  =HYPERLINK("https://docs.google.com/spreadsheets/d/1ER-tHrewjZ-JFJnI7Urg1hJBP2XwcnQ4mt_ZKvb9ZHM/edit#gid=0","https://docs.google.com/spreadsheets/d/1ER-tHrewjZ-JFJnI7Urg1hJBP2XwcnQ4mt_ZKvb9ZHM/edit#gid=0")   <- as written in B26
        values: B=https://docs.google.com/spreadsheets/d/1…
[27] A="GiveWell country-specific AMF calculations" | B="https://docs.google.com/a/givewell.org/spreadsheets/d/1xyzkfB6mBBlltx5PFihu_w9YiyzJN-J3aUfXZZseXzE/edit?usp=sharing"
[28] A="GiveWell estimates of regional malaria burdens" | B="https://docs.google.com/spreadsheets/d/14SBx-4aTAc35n_R3GOAre3HSJR8-VCS07ll6Mr37xjA/edit?usp=sharing"
[29] A="GiveWell household size analysis"
    B  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/GiveDirectly/household%20size%20analysis.xls","http://www.givewell.org/files/DWDA%202009/GiveDirectly/household%20size%20analysis.xls")   <- as written in B29
        values: B=http://www.givewell.org/files/DWDA%20200…
[30] A="GiveWell summary of studies discussed in Lengeler 2004"
    B  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/Interventions/Nets/Summary%20of%20ITN%20RCTs.xls","http://www.givewell.org/files/DWDA%202009/Interventions/Nets/Summary%20of%20ITN%20RCTs.xls")   <- as written in B30
        values: B=http://www.givewell.org/files/DWDA%20200…
[31] A="Habyarimanaa & Jack 2011" | B="http://zusharoadsafety.org/test/?wpdmdl=618"
[32] A="Habyarimanaa & Jack 2015" | B="http://zusharoadsafety.org/test/?wpdmdl=616"
[33] A="Haushofer and Shapiro 2013"
    B  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/haushofer_shapiro_uct_2013.11.16.pdf","http://files.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/haushofer_shapiro_uct_2013.11.16.pdf")   <- as written in B33
        values: B=http://files.givewell.org/files/DWDA%202…
[34] A="Haushofer and Shapiro 2016" | B="https://www.princeton.edu/~joha/publications/Haushofer_Shapiro_UCT_2016.04.25.pdf"
[35] A="Haushofer and Shapiro 2013 Appendix"
    B  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/Haushofer_Shapiro_UCT_Online_Appendix_2013.11.15.pdf","http://files.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/Haushofer_Shapiro_UCT_Online_Appendix_2013.11.15.pdf")   <- as written in B35
        values: B=http://files.givewell.org/files/DWDA%202…
[36] A="Haushofer and Shapiro 2013 Policy Brief"
    B  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/Haushofer%20and%20Shapiro%202013.pdf","http://files.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/Haushofer%20and%20Shapiro%202013.pdf")   <- as written in B36
        values: B=http://files.givewell.org/files/DWDA%202…
[37] A="Horton, Mannar and Wesley 2008"
    B  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/Interventions/Iodine/Horton,%20Mannar%20and%20Wesley%202008.pdf","http://files.givewell.org/files/DWDA%202009/Interventions/Iodine/Horton,%20Mannar%20and%20Wesley%202008.pdf")   <- as written in B37
        values: B=http://files.givewell.org/files/DWDA%202…
[38] A="Ioannidis 2005, "Why Most Published Research Findings Are False""
    B  =HYPERLINK("http://www.plosmedicine.org/article/info:doi/10.1371/journal.pmed.0020124","http://www.plosmedicine.org/article/info:doi/10.1371/journal.pmed.0020124")   <- as written in B38
        values: B=http://www.plosmedicine.org/article/info…
[39] A="Lengeler 2004"
    B  =HYPERLINK("http://www.cochrane.org/reviews/en/ab000363.html","http://www.cochrane.org/reviews/en/ab000363.html")   <- as written in B39
        values: B=http://www.cochrane.org/reviews/en/ab000…
[40] A="Lopez et al. 2006"
    B  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/Interventions/Global%20Burden%20of%20Disease%20and%20Risk%20Factors.pdf","http://www.givewell.org/files/DWDA%202009/Interventions/Global%20Burden%20of%20Disease%20and%20Risk%20Factors.pdf")   <- as written in B40
        values: B=http://www.givewell.org/files/DWDA%20200…
[41] A="McKenzie and Woodruff 2008"
    B  =HYPERLINK("http://siteresources.worldbank.org/DEC/Resources/Experimental_Evidence_on_Returns_to_Capital_and_Access_to_Finance_in-Mexico.pdf","http://siteresources.worldbank.org/DEC/Resources/Experimental_Evidence_on_Returns_to_Capital_and_Access_to_Finance_in-Mexico.pdf")   <- as written in B41
        values: B=http://siteresources.worldbank.org/DEC/R…
[42] A="Miguel and Kremer 2004"
    B  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/Interventions/Deworming/Miguel%20Kremer%20Worms%20-%20Identifying%20Impacts%20on%20Education%20and%20Health%20in%20the%20Presence%20of%20Treatment%20Externalities.pdf","http://www.givewell.org/files/DWDA%202009/Interventions/Deworming/Miguel%20Kremer%20Worms%20-%20Identifying%20Impacts%20on%20Education%20and%20Health%20in%20the%20Presence%20of%20Treatment%20Externalities.pdf")   <- as written in B42
        values: B=http://www.givewell.org/files/DWDA%20200…
[43] A="Net Cost spreadsheet" | C="Original AMF data available here: http://www.againstmalaria.com/FinancialInformation.aspx"
    B  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/Interventions/Nets/GiveWell%20net%20cost%20estimates%202013.xls","http://www.givewell.org/files/DWDA%202009/Interventions/Nets/GiveWell%20net%20cost%20estimates%202013.xls")   <- as written in B43
        values: B=http://www.givewell.org/files/DWDA%20200…
[44] A="SCI review"
    B  =HYPERLINK("http://www.givewell.org/international/top-charities/schistosomiasis-control-initiative","http://www.givewell.org/international/top-charities/schistosomiasis-control-initiative")   <- as written in B44
        values: B=http://www.givewell.org/international/to…
[45] A="SCI Treatment Numbers (October 2014)"
    B  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/SCI/SCI%20treatment%20numbers%20(October%202014).xlsx","http://www.givewell.org/files/DWDA%202009/SCI/SCI%20treatment%20numbers%20(October%202014).xlsx")   <- as written in B45
        values: B=http://www.givewell.org/files/DWDA%20200…
[46] A="WHO schistosomiasis treatment gap data"
    B  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/Blattman%20et%20al%202013.pdf","http://www.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/Blattman%20et%20al%202013.pdf")   <- as written in B46
        values: B=http://www.givewell.org/files/DWDA%20200…
[47] A="Worms at Work Spreadsheet (worms-at-work_Table 4_2012-08-02_final)"
    B  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/GiveDirectly/household%20size%20analysis.xls","http://www.givewell.org/files/DWDA%202009/GiveDirectly/household%20size%20analysis.xls")   <- as written in B47
        values: B=http://www.givewell.org/files/DWDA%20200…
[50] A="Other Useful Resources" | B="Please note that these resources began as internal documents. They have not been vetted as deeply as content within the CEA workbook."
[51] A="Cost-Effectiveness Analysis FAQ" | B="https://docs.google.com/document/d/1d2u67CAzrt7-sV32x32aHsOTSghtn2IVpOFronA-GbI/edit?usp=sharing"
[52] A="Emma Trefethen's Internal Document on Discount Rates" | B="https://docs.google.com/document/d/1_NhuiqbcdITySX8_fuU_RTJ3fXfQWoiLFL6_yIw97SQ/edit?usp=sharing"
[53] A="Google Sheet for Estimating "Number of Household Members that Benefit" Value" | B="https://docs.google.com/spreadsheets/d/112uuyYt6QLRZuJojwz6fHv4JQ-GHNeIpiT-SauY3kmM/copy"
[54] A="Google Sheet for Estimating the Value assigned to Preventing Malaria Deaths at Different Ages" | B="https://docs.google.com/a/givewell.org/spreadsheets/d/1i_f1yJE0x5zHIG89fkcA579Ij37keQPRYfMUxIXg2MU/edit?usp=sharing"
[55] A="Year of Life Lost Per Death Spreadsheet" | B="https://docs.google.com/spreadsheets/d/1yqZCbFIqjMlueoK9-A5JV0jiC6-vrT3RQpu3p0hq3Hs/copy" | C="Useful for calculating the DALY Value assigned to a life saved based on the expected life span of indivudals at given ages"
```
