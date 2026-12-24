# Healthcare Data Analysis Capstone

An educational healthcare analytics project combining Python, SQL and Power BI to explore patient visits, diagnoses, departments, costs and readmissions.

## Tools

- Python: pandas, SQLAlchemy and Jupyter Notebook
- Database: SQLite
- BI: Power BI Desktop
- Optional dashboard: Streamlit and Plotly

## Files currently in this repository

| File | Purpose |
|---|---|
| `healthcare_capstone.csv` | Main visit-level dataset |
| `patients_table.csv` | Patient dimension data |
| `healthcare_projecgt.ipynb` | Exploratory analysis notebook (original filename retained) |
| `python.txt` | Python/SQLAlchemy analysis examples |
| `SQL_quer.txt` | Database setup code and example SQL queries (mixed legacy notes) |
| `streamlit app.py` | Streamlit dashboard source |
| `Healthcare_analysis.pbix` | Power BI report |

## Set up the SQLite database

Create a virtual environment and install the packages:

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install pandas sqlalchemy streamlit plotly jupyter
```

From the repository root, create the database and tables:

```bash
python setup_database.py
```

Then launch the dashboard:

```bash
streamlit run "streamlit app.py"
```

Open `healthcare_projecgt.ipynb` in Jupyter to explore the analysis. Open the PBIX file with Power BI Desktop.

## SQL analysis questions

The project includes examples for monthly visit volume, common diagnoses, department-level cost, 30-day readmission, age-group readmission and rolling monthly cost. The query notes are being separated from the original Python setup notes as part of the repository cleanup.

## Limitations and responsible use

This is a learning project, not a clinical decision-support system. Do not use its outputs to diagnose, treat or make decisions about individual patients. Confirm data permissions and remove direct identifiers before publishing datasets. Metrics and business conclusions should be calculated from the committed data and validated before being reported.

## Author

Srividhya Yammani
