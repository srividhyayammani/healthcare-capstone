# Healthcare Data Analysis Capstone

An educational healthcare analytics project combining Python, SQL, SQLite, Streamlit and Power BI to explore fictional visit volume, diagnoses, departments and recorded costs.

> **Data notice:** The demo dataset is generated locally by `generate_synthetic_data.py`. Every record is fictional and is not derived from real patient records. This project is for descriptive analytics only, not clinical decision support or diagnosis.

## Technology

- Python, pandas, NumPy and SQLAlchemy
- SQLite for local relational storage
- Streamlit and Plotly for an interactive dashboard
- SQL for aggregation and analysis

## Repository structure

| File | Purpose |
|---|---|
| `generate_synthetic_data.py` | Generates reproducible fictional visit records |
| `setup_database.py` | Validates the generated CSV and builds SQLite tables |
| `app.py` | Streamlit dashboard |
| `sql/queries.sql` | Example SQLite analysis queries |
| `tests/` | Automated validation and database tests |
| `.github/workflows/ci.yml` | GitHub Actions checks |

Generated CSV and SQLite files are local artifacts and are excluded from version control.

## Run locally

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python generate_synthetic_data.py
python setup_database.py
streamlit run app.py
```

The default generator creates 8,000 fictional visits for 1,967 fictional patient IDs using a fixed random seed. Change the size or seed with:

```bash
python generate_synthetic_data.py --rows 1000 --patients 250 --seed 7
```

## Run tests

```bash
python -m pip install -r requirements-dev.txt
pytest -q
```

Tests use synthetic fixtures and do not validate clinical outcomes or a Power BI report.

## SQL examples

The `sql/queries.sql` file includes example queries for monthly visit counts, common diagnoses, department costs and readmission summaries. Generated values are artificial and must not be interpreted as clinical evidence, real-world prevalence, or operational benchmarks.

## Privacy and responsible use

- The previous dataset's provenance could not be established. It has been removed from this project branch rather than represented as verified synthetic or authorised data.
- The generator creates fictional identifiers and fictional attributes locally. Do not combine generated records with real patient data.
- Do not use this project to diagnose, treat, triage or make decisions about individual patients.
- Aggregate patterns in artificial data do not establish clinical relationships or causation.

## Validation status

Automated tests cover input validation and local database creation. Run the dashboard locally after generating the dataset. The previous Power BI report and notebook are excluded from this cleaned demo branch pending a privacy and provenance review. They should only be restored after confirming they contain no unverified source records or embedded sensitive data.

## Author

Srividhya Yammani
