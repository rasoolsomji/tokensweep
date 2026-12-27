# Costing (Joel Attempt 1)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Costing"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall" | G="Geo1" | H="Geo2" | I="Geo3" | J="Geo4" | K="Geo5" | L="Geo6" | M="Geo7" | N="Geo8" | O="Geo9" | P="Geo10" | Q="Source"
[3] A="Fixed costs"
[4] A="Initial fixed costs" | B="Year 1 costs for comprehensive pilot (1,000-1,500 participants): PERSONNEL: • Clinical Director: $60,000/year (licensed clinical psychologist, program leadership) • Operations Manager: $40,000/year (logistics, partnerships, recruitment) • Technology Lead: $50,000/year (platform development, WhatsApp integration) • 2-3 Lay Counselors: $7,000 each ($21,000 total; ₹20,000/month per ASHA wage scale) P…" | C="Year 1 pilot costs (India focus): • Intervention adaptation & materials: $60,000 • Cultural adaptation process: $40,000 • Training curriculum development: $50,000 • Initial lay counselor training (15 counselors): $21,000 • Platform development (WhatsApp chatbot): $50,000 • Partnership development: $15,000 • M&E systems setup: $10,000 • Regulatory clearances: $8,000 • Initial supervision infrastruc…" | D="Based on Kaya Guides operational data 2023-24, WHO implementation budgets" | E="2023 USD"
    F  entered values: F=400000  fmt #,##0
[5] A="Additional fixed costs - Personnel at Scale" | B="Ongoing fixed costs at scale (15,000 participants/year, Year 3+): PERSONNEL AT SCALE: • Leadership team: $150,000 - Clinical Director: $60K - Operations Manager: $45K - Technology Lead: $45K • 15 Lay Counselors: $105,000 (₹20,000/month = $3,000/year each; India ASHA wage scale) - Each supports 30 participants × 8 cohorts = 240 participants/year - 15 counselors × 240 = 3,600 capacity; conservative …" | C="Personnel costs at scale (15,000 participants/year): • Program Director/Clinical Director: $150,000 • Operations Manager: $105,000 • Administrative support: $30,000 Total: $285,000/year" | D="Based on Kaya Guides & research estimates" | E="2023 USD" | Q="Sources for salary and cost data: INDIAN SALARY DATA: • ASHA workers: ₹20,000/month per Government of India wage scales - National Health Mission documentation - State-level ASHA compensation schemes • Clinical psychologists: ₹450,000/year average in India - PayScale India, Glassdoor data - NGO sector compensation surveys PROGRAM COSTS: • Kaya Guides implementation data: - $3.93 marginal cost at 1…"
    F  entered values: F=285000  fmt #,##0
[6] A="Additional fixed costs - Program Operations at Scale" | B="PROGRAM OPERATIONS: • Platform/technology: $50,000 - WhatsApp Business API fees - Server hosting for chatbot - Ongoing content updates and improvements - Platform maintenance and tech support • Training new cohorts: $30,000 - 6-day training for replacement counselors (turnover) - Refresher training for existing counselors - Supervisor development • M&E systems: $20,000 - Outcome tracking and data …" | C="Program Operations: • Platform/technology maintenance: $50,000 • Training & professional development: $30,000 • Quality assurance & supervision: $20,000 • Marketing/recruitment: $25,000 Total: $125,000/year" | D="Research report estimates"
    F  entered values: F=125000  fmt #,##0
[7] A="Additional Fixed costs - Overhead/admin" | B="OVERHEAD/ADMIN: $90,000 (~30% of direct costs) • Office space, utilities • Management and coordination • Financial/HR administration • Compliance and regulatory" | C="Overhead/Admin (30% of direct costs): • Office space & utilities: $40,000 • Financial management: $30,000 • Legal & compliance: $20,000 • General administration: $33,000 Total: $123,000/year" | D="Standard 30% overhead assumption"
    F  entered values: F=123000  fmt #,##0
[8] A="Annual fixed costs - at scale" | B="All upfront costs (adaptation, platform development, initial training) included in year 1 fixed costs" | C="Total annual fixed costs when at scale (Years 2+)" | E="2023 USD"
    D  entered values: D=0
    F  =F5+F6+F7   <- as written in F8  fmt #,##0
        values: F=533000
[10]
    A  ="Variable costs (per "&'Assumptions & Guidance'!B5&")"   <- as written in A10
        values: A=Variable costs (per Person treated)
[11] B="Per-participant variable costs breakdown (at scale, 15,000 participants/year): GUIDANCE TIME: $1.50 per participant • 15-20 minutes weekly × 5 weeks = 90 minutes total guidance per participant • Lay counselor salary: ₹20,000/month ($240/year, Indian ASHA wage scale) • Each counselor supports 30 active participants weekly (rolling cohorts) • 30 participants × 1.5 hours = 45 hours/month of guidance …" | C="EXACT COST BREAKDOWN PER PARTICIPANT: 1. LAY COUNSELOR TIME: $1.50 • Weekly calls: 15 minutes × 6 weeks = 90 minutes total • Counselor wage: ₹20,000/month = $240/month • Working hours: 160 hours/month • Hourly rate: $240 ÷ 160 = $1.50/hour • Cost: $1.50/hour × 1.5 hours = $2.25 • But each counselor handles 30 participants simultaneously • Actual cost: $45 ÷ 30 = $1.50 per participant 2. CLINICAL S…" | D="Kaya Guides actual costs: $3.93 marginal at scale, $34 full cost" | E="2023 USD"
    A  ="Variable costs (per "&'Assumptions & Guidance'!B5&")"   <- as written in A11
        values: A=Variable costs (per Person treated)
    F  entered values: F=34  fmt #,##0
[13] A="Total costs - at scale"
[14] A="Total initial fixed costs" | B="Year 1 fixed costs (no delay assumed)" | C="Calculation" | E="2023 USD"
    F  =F4   <- as written in F14  fmt #,##0
        values: F=400000
[15] A="Total fixed costs - at scale" | B="Annual fixed costs when at scale (discounted for time to scale)" | C="Calculation" | E="2023 USD"
    F  =F8   <- as written in F15  fmt #,##0
        values: F=533000
[16] A="Total variable cost" | B="= variable cost * reach (from reach) * (1-discount rate)^delay in reaching scale (from tractability and counterfactuals)" | C="Calculation" | E="2023 USD"
    F  =F11*Reach!F3*(1-'Assumptions & Guidance'!$B$13)^'Tractability & Counterfactuals'!F7   <- as written in F16  fmt #,##0
        values: F=690427.0944
[17] A="Total" | B="Sum above" | C="Calculation" | E="2023 USD"
    F  =SUM(F15:F16)   <- as written in F17  fmt #,##0
        values: F=1223427.094
```
