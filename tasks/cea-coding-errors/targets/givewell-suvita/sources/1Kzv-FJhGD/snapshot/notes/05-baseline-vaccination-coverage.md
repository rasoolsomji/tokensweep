# Notes: Baseline vaccination coverage

- **B2** [also B21]: We average data from 2015-2019 here to capture vaccination coverage over the most recent 5 years (to estimate probability of death among unvaccinated children under 5).
- **A8**: "As of Dec 31, 2020, nine countries in sub-Saharan Africa are yet to introduce the rotavirus vaccine, which include the Central African Republic, Chad, Comoros, Equatorial Guinea, Gabon, Guinea, Nigeria, Somalia, and South Sudan." Okafor and Ekwunife 2021, Pg. e1088 (https://doi.org/10.1016/S2214-109X(21)00220-5)
- **B11**: Archived link: https://files.givewell.org/files/DWDA%202009/NewIncentives/Nigeria__WHO_and_UNICEF_estimates_of_immunization_coverage__2019_revision.pdf
- **A15**: https://vizhub.healthdata.org/lbd/vaccines Use DPT1 coverage 2016
- **A16**: https://vizhub.healthdata.org/lbd/vaccines Use DPT3 coverage 2016
- **A17**: This calculation estimates effective DPT coverage, taking estimates of the percent of vaccine efficacy attributed to each dose into account (see cell formula).
- **E30**: We assume partial vaccination leads to 68% of efficacy from full vaccination (see cell B30). As a result, for DTP, we assume "effective coverage" of 0.47 + (0.68*(0.55-0.47)), i.e., the 8 pp who receive at least 1 but not all 3 get 68% of the efficacy. This is a rough guess. For vaccines only reporting third dose, we assume uptake of first dose is the same as DTP1.
- **C43** [also C44 C45]: We've set these to be in line with the efficacy achieved by going from 0 to 1 doses, 0 to 2 doses, and 0 to 3 doses in our partial vaccine adjustment calculations. These are described here: https://docs.google.com/spreadsheets/d/1mMcICODQo8z1dv7gArsPhjt_7lOeo00ynIGvwyntGFY/edit#gid=315318315
