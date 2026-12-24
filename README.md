# Healthcare Data Analysis Capstone

An educational healthcare analytics project combining Python, SQL, SQLite, Streamlit and Power BI to explore visit volume, diagnoses, departments and recorded costs.

> **Scope:** This is a descriptive analytics project, not a clinical decision-support or diagnostic system.

## Technology

- Python, pandas and SQLAlchemy
- SQLite for local relational storage
- Streamlit and Plotly for an interactive dashboard
- SQL for aggregation and analysis
- Jupyter Notebook and Power BI Desktop for exploratory/BI work

## Repository structure

| File | Purpose |
|---|---|
| `healthcare_capstone.csv` | Visit-level dataset |
| `patients_table.csv` | Patient-level dimension data |
| `setup_database.py` | Validates the CSV and builds SQLite tables |
| `app.py` | Standard Streamlit dashboard entry point |
| `streamlit app.py` | Original dashboard file retained for reference |
| `sql/queries.sql` | Example SQLite analysis queries |
| `healthcare_projecgt.ipynb` | Original exploratory notebook |
| `Healthcare_analysis.pbix` | Power BI report |
| `tests/` | Automated tests for validation and database creation |
| `.github/workflows/ci.yml` | GitHub Actions syntax and test checks |

## Run locally

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python setup_database.py
streamlit run app.py
```

The database is generated locally as `healthcare.db` and is excluded from version control.

## Run tests

```bash
python -m pip install -r requirements-dev.txt
pytest -q
```

The tests use small synthetic fixtures to verify CSV validation, date and ID checks, patient-dimension consistency, readmission flags, and SQLite table creation. They do not validate clinical outcomes or the Power BI report.

## SQL examples

The `sql/queries.sql` file includes example queries for monthly visit counts, common diagnoses, department costs and readmission summaries. Review the source column definitions and missing-value conventions before interpreting any metric. In particular, the meaning and observation window of `readmitted_30d` must be documented before interpreting it as a readmission rate.

## Data privacy and responsible use

- The repository contains patient-like identifiers and demographic/health-related fields, including diagnoses, laboratory-like measurements and outcomes.
- **Dataset provenance and licence are not documented in this repository.** Do not represent the records as real patient data or redistribute them as a public dataset without evidence that the data is synthetic or that you have explicit rights and appropriate de-identification.
- If provenance and permission cannot be established, replace the committed records with a clearly labelled synthetic dataset before presenting this repository as a public healthcare-data portfolio project.
- Use only data that you are authorised to process and publish.
- Do not use this project to diagnose, treat, triage or make decisions about individual patients.
- Aggregate associations are descriptive and do not establish causation.

## Validation status

Automated unit tests and GitHub Actions checks have been added. The dashboard should still be run locally against the committed CSV, and the original notebook and Power BI report should be reviewed for reproducibility before claiming end-to-end validation. No clinical or business performance claims are asserted in this README.

## Author

Srividhya Yammani
