# AI-Based Data Management

A simple project that uses machine learning to automatically manage data quality.

## Features
- Load CSV / Excel / JSON files
- Automatic data profiling (missing values, duplicates, data types)
- Smart cleaning: column standardisation, type inference, duplicate removal,
  **KNN imputation** for numeric gaps, mode fill for categories
- **Isolation Forest** anomaly detection
- Stores results in SQLite + CSV + JSON report
- Optional Streamlit dashboard

## Setup
```
pip install -r requirements.txt
```

## Run
```
python generate_sample.py        # creates data/sample_data.csv (messy demo data)
python main.py                   # or: python main.py your_file.csv
streamlit run app.py             # optional web UI
```

## Output (in `output/`)
`cleaned_data.csv`, `anomalies.csv`, `report.json`, `data.db`

## Structure
```
main.py            CLI entry point
app.py             Streamlit dashboard
generate_sample.py demo data generator
src/               data_loader, profiler, cleaner, anomaly, database, pipeline
```
