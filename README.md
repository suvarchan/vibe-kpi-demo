# City KPI demo

The ETL loads `data/city_kpi.csv` into `data/db/city_kpi.db`. The KPI query uses a parameterized SQL statement so city names are treated as values.

Run these commands from the repository root after activating the virtual environment:

```sh
pip install -r requirements.txt
python etl.py
python kpi.py
pytest
```
