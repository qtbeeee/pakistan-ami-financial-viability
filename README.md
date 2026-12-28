# Financial Viability & Targeting Framework for Smart Metering (AMI) in Pakistan

A 10-year Discounted Cash Flow (DCF) cost-benefit model and distribution transformer (DT) targeting analysis evaluating Advanced Metering Infrastructure (AMI) across Pakistan's 9 reporting XW-DISCOs using FY 2024-25 NEPRA regulatory data and PIDE survey evidence.

## Headline Findings

* **Blanket single-phase rollout is financially unviable:** Metering all 36.62 million consumers across 9 reporting XW-DISCOs costs **PKR 1,111.1 billion** at LESCO's 5-year average rate (PKR 30,335/meter). Operating cost savings from eliminating manual meter reading (PKR 504/year; PKR 2,848 10-year PV at 12%) cover less than 10% of upfront CAPEX and turn negative (-PKR 1,540/year) under recurring telecom fees and a 7% annual defect replacement rate.
* **Severe capital misallocation under blanket deployment:** **81.3% (PKR 903.4B)** of blanket CAPEX lands in five Tier-1 DISCOs (IESCO, FESCO, GEPCO, LESCO, MEPCO) that already collect over 100% of billings and operate near allowed loss thresholds. Meanwhile, four high-loss utilities (PESCO, QESCO, SEPCO, HESCO) serve just **18.7% of consumers** yet generate **76.5% of T&D breach losses** (PKR 203.1B of PKR 265.0B) and 100% of gross recovery shortfalls.
* **3-phase commercial and agricultural meters are self-financing:** Because 3-phase consumption (34,107 kWh/yr) is nearly 10x typical residential use (3,600 kWh/yr), a PKR 50,000 meter breaks even at just **0.70% to 1.81%** newly billed consumption. At an illustrative 5% recovery gain, payback is **1.5 to 3.2 years** across every utility (NPV of +PKR 83k to +PKR 290k), remaining viable even at PKR 60,000 local vendor pricing (1.7 to 3.8 years).
* **Transformer-level (PMT) metering cuts upfront CAPEX by 60% to 76%:** Deploying pole-mounted transformer meters as a diagnostic screening layer isolates theft hotspots before committing consumer-level CAPEX. Annual T&D breach losses exposed per transformer reach PKR 5,857k/yr in QESCO and PKR 3,569k/yr in SEPCO against a PKR 100k basic DT meter cost.
* **Hardware fails without enforcement and consumer consent:** PIDE survey data (n = 2,000) shows willingness to bear full meter costs drops from 49.5% in Faisalabad to 10.5% in Sukkur, where 93.0% prefer monthly installments. Consumer satisfaction reaches 85.9% in MEPCO (83% consent) versus 27.3% in LESCO (0% consent).

---

## Visual Summary

### Single-Phase Breakeven Recovery Hurdles vs. 3-Phase Benchmark
![Single-Phase Breakeven Hurdles](figures/figure2.png)

### Cross-DISCO Blanket CAPEX & Consumer Cost-Sharing Preferences
![Blanket CAPEX and Consumer WTP](figures/figure3.jpg)

### Extreme Loss Concentration & Annual Financial Loss per Transformer
![Loss Concentration by Transformer](figures/02_loss_concentration_by_dt.jpg)

### Institutional Constraints: Consent, Enforcement & Organizational Capital
![Institutional and Organizational Proof](figures/figure4.jpg)

*(Additional AMI cost structure breakdown is in `figures/figure1.png`, and the full 25-page policy report is in `docs/econ_4414_report-1.pdf`.)*

---

## Core Financial Results

### 1. Operating Cost Stress Test (Per Meter, 10-Year PV at 12%)

| OPEX Scenario | Avoided Manual (PKR/yr) | AMI OPEX (PKR/yr) | Net Saving (PKR/yr) | 10-Yr PV (PKR) |
| :--- | :---: | :---: | :---: | :---: |
| IESCO Reported AMI OPEX (Base) | 840 | 336 | +504 | +2,847.7 |
| LESCO Recurring Comms Only | 840 | 840 | 0 | 0.0 |
| LESCO Comms + 7% Defect Replacement | 840 | 2,380 | -1,540 | -8,701.3 |

### 2. 3-Phase Commercial & Agricultural Meter Viability (34,107 kWh/yr)

| 3-Phase CAPEX | Recovery Regime | Breakeven Recovery (%) | 10-Yr NPV @ 5% (PKR) | Payback @ 5% |
| :--- | :--- | :---: | :---: | :---: |
| PKR 50k (LESCO All-In) | 100% (Tier-1 DISCOs) | 0.70% | +289,616 | 1.5 yrs |
| PKR 50k (LESCO All-In) | 91.5% (PESCO) | 0.77% | +260,991 | 1.6 yrs |
| PKR 50k (LESCO All-In) | 74.2% (SEPCO) | 0.94% | +202,730 | 1.9 yrs |
| PKR 50k (LESCO All-In) | 38.7% (QESCO) | 1.81% | +83,177 | 3.2 yrs |
| PKR 60k (Local Vendor) | 100% (Tier-1 DISCOs) | 0.85% | +279,616 | 1.7 yrs |
| PKR 60k (Local Vendor) | 91.5% (PESCO) | 0.93% | +250,991 | 1.9 yrs |
| PKR 60k (Local Vendor) | 74.2% (SEPCO) | 1.14% | +192,730 | 2.2 yrs |
| PKR 60k (Local Vendor) | 38.7% (QESCO) | 2.19% | +73,177 | 3.8 yrs |

*Full 6-tab workbook (OPEX stress test, single-phase breakeven matrix, 3-phase viability, 10-year base cash flow schedule, NEPRA FY24-25 DISCO dataset, and city WTP data) is in `data/Finding3_Economic_Viability.xlsx`.*

---

## Policy Recommendations

1. **Reallocate capital toward proven returns:** Halt blanket single-phase rollouts in Tier-1 DISCOs. Prioritize 3-phase commercial and agricultural connections nationwide, and concentrate initial residential AMI pilots in PESCO (37.2% loss, 91.5% recovery).
2. **Deploy transformer-level diagnostics with enforcement:** Roll out pole-mounted transformer (PMT) meters paired with GIS consumer indexing, decentralized HES/MDM capacity, retrained audit squads, and strict SLA deadlines for tamper alerts.
3. **Reform procurement and sequence remote regions:** Shift from inflated local pricing to competitive import-scale procurement (saving up to PKR 338.3B on blanket equivalents) and prioritize collection reforms before hardware deployment in QESCO, SEPCO, and HESCO.
4. **Protect low-income households:** Exempt lifeline and low-income consumers from upfront meter fees and offer structured monthly installments alongside transparent pre-installation billing communication.

---

## Role & Attribution

Co-authored with Zaina Khan for ECON 4414 (Topics in Energy Economics) at LUMS, Fall 2026.

* **My Contributions (Qutab Muhammad):** Designed and built the 10-year DCF financial viability model and Excel workbook, conducted the NEPRA FY 2024-25 DISCO loss-concentration and transformer-level targeting analysis, generated all quantitative charts, and authored Findings 3 and 4, Policy Implications, and Technical Appendices.
* **Data Sources:** NEPRA Performance Evaluation Report FY 2024-25; Malik et al. (2025, PIDE Research Report RR-216); Meeks et al. (2023, *JEEM*); Meeks, Pless, & Wang (2026, *Management Science*).

---
