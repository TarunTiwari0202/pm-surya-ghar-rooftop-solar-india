# India’s Rooftop Solar Boom: Which States Are Leading Under PM Surya Ghar?

An exploratory data analysis and data visualization project examining state- and UT-wise progress under **PM Surya Ghar: Muft Bijli Yojana (PMSG: MBY)** using Python (`pandas`, `matplotlib`, `seaborn`), paired with the scheme's 2026 national expansion past **50 lakh** benefitted households toward its **1 crore (100 lakh)** residential target by FY 2026–27.

---

## Executive Snapshot

* **State-Wise Baseline (As on December 9, 2025, via PIB release dated December 16, 2025):**
  * **19,45,758** rooftop solar (RTS) systems installed across **36 States/UTs**
  * **24,35,196** households benefitted
  * **7,71,580** consumers reported with zero energy charges during a billing period (as reported by DISCOMs)
  * **17,74,131** installations with Central Financial Assistance (CFA) disbursed
* **National Momentum (2026 Milestones):**
  * Crossed **50 lakh** benefitted households in **August 2026** (`50.06 lakh` reported on August 4, 2026), passing the halfway mark toward the `1 crore` household goal
  * Continued scaling in late 2026 (`~65 lakh` in November 2026 and `70 lakh+` benefitted households reported by December 2026)

---

## Visual Highlights

### Executive Dashboard (Dec 9, 2025 State Baseline)
![Executive Dashboard](charts/00_executive_dashboard.png)

### Top 10 States by Households Benefitted
![Top 10 States](charts/01_top10_households.png)

### Concentration Curve (Pareto Analysis)
![Pareto Concentration](charts/02_pareto_concentration.png)

### Systems Installed vs. Households Benefitted
![Systems vs Households](charts/03_systems_vs_households.png)

### Subsidy (CFA) Disbursal Efficiency
![CFA Disbursal Efficiency](charts/04_cfa_disbursal_efficiency.png)

### Zero-Bill Realization Share
![Zero Bill Share](charts/05_zero_bill_share.png)

### National Growth Trajectory (Dec 2025 – Late 2026)
![National Milestones](charts/08_national_milestones.png)

---

## Project Structure

```text
pm-surya-ghar-analysis/
├── charts/
│   ├── 00_executive_dashboard.png
│   ├── 01_top10_households.png
│   ├── 02_pareto_concentration.png
│   ├── 03_systems_vs_households.png
│   ├── 04_cfa_disbursal_efficiency.png
│   ├── 05_zero_bill_share.png
│   └── 08_national_milestones.png
├── data/
│   ├── raw/
│   │   └── Press Release Page _ Press Information Bureau.pdf
│   └── processed/
│       └── pmsg_mby_statewise_2025_12_09.csv
├── notebooks/
│   ├── 01_setup_and_kpis.ipynb
│   ├── 02_top10_households.ipynb
│   ├── 03_pareto_concentration.ipynb
│   ├── 04_systems_vs_households.ipynb
│   ├── 05_cfa_disbursal_efficiency.ipynb
│   ├── 06_zero_bill_share.ipynb
│   ├── 07_executive_dashboard.ipynb
│   └── 08_national_milestones.ipynb
├── src/
│   └── analyze_surya_ghar.py
├── .gitignore
├── README.md
└── requirements.txt
