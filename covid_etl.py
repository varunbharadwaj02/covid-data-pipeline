import requests
import pandas as pd # type: ignore
import sqlite3
from datetime import datetime

# Step 1: Fetch data
url = "https://disease.sh/v3/covid-19/countries"
response = requests.get(url)
data = response.json()

# Step 2: Clean it
df = pd.json_normalize(data)
df = df[[
    'country', 'cases', 'todayCases', 'deaths', 'todayDeaths',
    'recovered', 'todayRecovered', 'active', 'critical',
    'casesPerOneMillion', 'deathsPerOneMillion', 'tests', 'testsPerOneMillion',
    'population', 'continent'
]]
df.columns = [
    'country_name', 'total_cases', 'new_cases', 'total_deaths', 'new_deaths',
    'total_recovered', 'new_recovered', 'active_cases', 'critical_cases',
    'cases_per_million', 'deaths_per_million', 'total_tests', 'tests_per_million',
    'population', 'continent'
]
df['date'] = datetime.utcnow().strftime('%Y-%m-%d')

# Step 3: Store in SQLite
conn = sqlite3.connect("C:/Users/tsaiv/OneDrive/Desktop/DB/covid_data.db")
df.to_sql("covid_stats", conn, if_exists="append", index=False)
conn.close()

# Step 4: Export to CSV
df.to_csv("cleaned_covid_data.csv", index=False)

print("ETL complete. Data stored and exported.")
