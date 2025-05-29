# COVID-19 Data Engineering Pipeline

A simple ETL pipeline to fetch global COVID-19 data from a public API, clean and store it in a SQLite database, and export it as a CSV.

## 🔧 Tech Stack

- Python
- Pandas
- SQLite
- Public API: disease.sh

## 📈 Features

- API integration for COVID-19 data
- Data cleaning and renaming with Pandas
- Storage into a SQLite database
- Export cleaned data to CSV
- Ready for automation (via cron or Python `schedule`)

## 🚀 How to Run

```bash
pip install -r requirements.txt
python covid_etl.py
```

## 📂 Output

- `covid_data.db`: SQLite database
- `cleaned_covid_data.csv`: Final clean dataset
