# Manufacturing Quality Intelligence (MQI)

### Manufacturing Analytics | Quality Intelligence | Operational Performance

![Version](https://img.shields.io/badge/Version-1.1.0-blue)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)
[![Data Validation](https://github.com/Subhan14-3/manufacturing-quality-intelligence/actions/workflows/data-validation.yml/badge.svg)](https://github.com/Subhan14-3/manufacturing-quality-intelligence/actions/workflows/data-validation.yml)

An interactive manufacturing analytics application for investigating
component-related incidents, identifying recurring quality issues,
monitoring operational performance and prioritising investigations.

[![Launch Dashboard](https://img.shields.io/badge/Launch%20Dashboard-Open%20Application-00B894?style=for-the-badge&logo=streamlit&logoColor=white)](https://mqi-insights.streamlit.app/)

---

## Executive Overview

![Executive Overview](screenshots/overview.png)

## The Business Problem

Manufacturing and assembly operations generate significant volumes
of incident data involving missing, damaged and non-conforming
components.

These records can provide valuable insight into recurring operational
problems, material exposure and assembly performance.

Manufacturing Quality Intelligence was developed to explore how
automated data processing, statistical analysis and interactive
visualisation can support operational decision-making.

The application brings component-level investigation, financial
analysis and quality monitoring together within a single workspace.

---

## Key Performance Indicators

The demonstration dataset contains 10,000 synthetic manufacturing
incidents covering January to December 2025.

| Performance Indicator | Result |
|---|---:|
| Total Manufacturing Incidents | 10,000 |
| Total Affected Units | 24,928 |
| Unique Component Numbers | 120 |
| Assembly Stations | 6 |
| Manufacturing Programmes | 3 |
| Affected Material Value | £529,345.25 |
| SLA Performance | 77.05% |
| SLA Breaches | 2,295 |
| Flagged Components | 13 |
| Critical Investigation Priorities | 1 |

All results are derived from synthetic data.

Material value represents the quantity of affected components
multiplied by their unit price. Actual financial losses may differ.

---

## Analytical Findings

### 1. Incident Distribution

| Issue Classification | Incidents | Percentage | Material Value |
|---|---:|---:|---:|
| Missing | 5,197 | 51.97% | £269,556.50 |
| Damaged | 2,940 | 29.40% | £160,983.75 |
| Non-Conforming | 1,863 | 18.63% | £98,805.00 |
| **Total** | **10,000** | **100%** | **£529,345.25** |

Missing components account for the largest proportion of recorded
incidents within the demonstration dataset.

### 2. Recurring Component Investigation

The anomaly detection module identified an unusually high
concentration of incidents involving a retaining washer.

| Investigation Metric | Result |
|---|---|
| Component Number | CMP-100001 |
| Description | Retaining Washer |
| Total Incidents | 659 |
| Repeat Occurrences | 658 |
| Affected Units | 1,657 |
| Primary Assembly Station | ST-04 |
| Incidents at ST-04 | 601 |
| Station Concentration | 91.20% |
| Material Exposure | £2,071.25 |
| SLA Breaches | 127 |
| Investigation Priority | Critical |

This pattern was deliberately introduced during synthetic data
generation to evaluate whether the analytical logic could identify
a recurring station-specific issue without hard-coding the affected
component or station into the detection algorithm.

### 3. Investigation Priorities

| Priority | Components |
|---|---:|
| Critical | 1 |
| High | 0 |
| Medium | 12 |
| Low | 107 |
| **Total** | **120** |

---

## Dashboard Capabilities

### Executive Overview

- Manufacturing performance indicators
- Monthly incident trends
- Issue distribution
- Recurring component identification
- Dynamic operational insights

### Manufacturing Quality

- Missing component analysis
- Damaged component analysis
- Non-conforming component monitoring
- Kit and non-kit comparisons
- Component category classification

### Component Intelligence

- Individual component investigation
- Historical incident records
- Station-level distribution
- Component financial exposure
- Root cause breakdown

### Assembly Performance

![Assembly Performance](screenshots/assembly.png)

- Interactive assembly station heatmaps
- Monthly incident concentration
- Build-level performance
- Resolution time monitoring
- SLA compliance analysis

### Risk and Anomaly Detection

![Risk and Anomaly Detection](screenshots/risk.png)

- Statistical frequency outlier detection
- Station concentration monitoring
- Financial exposure ranking
- Automated investigation prioritisation
- Critical component alerts

### Root Cause Analysis

![Root Cause Analysis](screenshots/pareto.png)

- Interactive Pareto analysis
- Cumulative incident contribution
- Leading root cause identification
- Root cause frequency analysis

### Financial Intelligence

- Affected material value
- Free-of-charge component tracking
- Average incident value
- High-value component identification
- Financial exposure ranking

---

## Anomaly Detection Methodology

The application combines statistical outlier detection with
configurable investigation rules.

### Interquartile Range (IQR)

Component incident frequencies are evaluated using the
interquartile range.

```text
IQR = Q3 - Q1

Upper Threshold = Q3 + (1.5 × IQR)
```

Components exceeding the upper threshold are flagged for
unusually frequent incidents.

### Investigation Rules

| Detection Metric | Threshold |
|---|---|
| Incident Frequency | Above IQR upper threshold |
| Station Concentration | 50% or greater |
| SLA Breach Rate | 35% or greater |
| Financial Exposure | Top 10 ranked components |
| Minimum Sample for Percentage Rules | 20 incidents |

### Priority Classification

| Priority | Classification Logic |
|---|---|
| Low | No active signals |
| Medium | One active signal |
| High | Two active signals |
| Critical | Three or more active signals, or simultaneous frequency and concentration flags |

These thresholds are demonstration assumptions and require
calibration before operational deployment.

Investigation priorities do not represent engineering safety
classifications or confirmed component defects.

---

## System Architecture

```mermaid
flowchart TD
    A[Synthetic Data Generator] --> B[Manufacturing Dataset]
    B --> C[Automated Data Validation]
    B --> D[Analytics Engine]
    B --> E[Anomaly Detection]
    D --> F[Analytical Reports]
    E --> G[Component Risk Reports]
    B --> H[Streamlit Dashboard]
    G --> H
    H --> I[Interactive Investigation]
    H --> J[CSV Export]
```

---

## Technology Stack

| Technology | Application |
|---|---|
| Python | Application development and analytical processing |
| Pandas | Data transformation and aggregation |
| Plotly | Interactive visualisation |
| Streamlit | Web application development |
| GitHub Actions | Automated data validation |
| GitHub Codespaces | Cloud development environment |
| Streamlit Community Cloud | Application hosting |

---

## Repository Structure

```text
manufacturing-quality-intelligence/
│
├── .github/
│   └── workflows/
│       └── data-validation.yml
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── incidents.csv
│
├── reports/
│   ├── alerts.csv
│   ├── causes.csv
│   ├── component_risk.csv
│   ├── issues.csv
│   ├── monthly.csv
│   ├── parts.csv
│   ├── station_parts.csv
│   └── stations.csv
│
├── screenshots/
│   ├── overview.png
│   ├── assembly.png
│   ├── risk.png
│   └── pareto.png
│
├── src/
│   ├── generate_data.py
│   ├── validate_data.py
│   ├── analyse_incidents.py
│   └── detect_anomalies.py
│
├── requirements.txt
└── README.md
```

---

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/Subhan14-3/manufacturing-quality-intelligence.git
```

### 2. Navigate to the project directory

```bash
cd manufacturing-quality-intelligence
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Generate the synthetic dataset

```bash
python src/generate_data.py
```

### 5. Validate data quality

```bash
python src/validate_data.py
```

### 6. Generate analytical reports

```bash
python src/analyse_incidents.py
```

### 7. Execute anomaly detection

```bash
python src/detect_anomalies.py
```

### 8. Launch the application

```bash
python -m streamlit run dashboard/app.py
```

---

## Automated Data Quality Validation

The project includes automated validation checks covering:

- Duplicate incident identification
- Missing mandatory fields
- Date validation
- Component quantity validation
- Financial consistency
- Free-of-charge classification
- Kit association integrity
- Issue classification
- Response and resolution time consistency
- SLA calculation accuracy
- Dataset structure and record count

GitHub Actions executes the validation workflow on pushes to
the main branch and pull requests targeting main.

---

## Project Roadmap

### Completed

- [x] Synthetic manufacturing dataset
- [x] Reproducible data generation
- [x] Automated data quality validation
- [x] Continuous integration workflow
- [x] Manufacturing analytics engine
- [x] Statistical anomaly detection
- [x] Financial exposure analysis
- [x] Component-level investigation
- [x] Assembly station heatmaps
- [x] Interactive Pareto analysis
- [x] Seven-page interactive dashboard
- [x] Downloadable CSV reports
- [x] Cloud deployment

### Future Development

- [ ] Custom CSV and Excel dataset uploads
- [ ] Configurable SLA thresholds
- [ ] Configurable anomaly detection rules
- [ ] Predictive incident modelling
- [ ] Automated executive reporting
- [ ] PDF report generation
- [ ] SQL database integration
- [ ] Automated trend commentary
- [ ] Expanded automated testing

---

## Data Privacy and Limitations

All manufacturing records used in this project are synthetically
generated.

The project contains no proprietary production records,
confidential manufacturing information or identifiable customer data.

The analytical results demonstrate software functionality and
should not be interpreted as findings about an actual manufacturing
organisation.

Incident frequency alone cannot establish defect rates without
corresponding production volume and component usage data.

---

## Author

**Muhammad Subhan Shafiq**

Business Intelligence | Manufacturing Analytics | Supply Chain Intelligence

Gloucester, United Kingdom

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/muhammad-subhan-shafiq-31b63b230/)

[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?logo=github&logoColor=white)](https://github.com/Subhan14-3)

---

## Feedback and Contributions

Feedback, feature suggestions and analytical improvements are welcome.

Please raise an issue through the repository to report bugs,
suggest enhancements or discuss potential improvements.
