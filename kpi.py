"""Read city KPI rows from the SQLite database created by etl.py."""

from pathlib import Path
import sqlite3

import pandas as pd


DATABASE = Path(__file__).resolve().parent / "data" / "db" / "city_kpi.db"


def city_kpi(city: str) -> pd.DataFrame:
    """Return KPI rows for exactly the requested city, safely parameterized."""
    with sqlite3.connect(DATABASE) as connection:
        return pd.read_sql_query(
            "SELECT city, kpi, value, period FROM city_kpi WHERE city = ? ORDER BY kpi",
            connection,
            params=(city,),
        )


if __name__ == "__main__":
    print(city_kpi("Mumbai").to_string(index=False))
