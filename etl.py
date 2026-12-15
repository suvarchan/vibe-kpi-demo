"""Load the city KPI CSV into a local SQLite database."""

from pathlib import Path
import sqlite3

import pandas as pd


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "data" / "city_kpi.csv"
DATABASE = ROOT / "data" / "db" / "city_kpi.db"


def run_etl() -> None:
    """Create/replace the city_kpi table from the source CSV."""
    frame = pd.read_csv(SOURCE)
    DATABASE.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DATABASE) as connection:
        frame.to_sql("city_kpi", connection, if_exists="replace", index=False)
    print(f"Loaded {len(frame)} rows into {DATABASE}")


if __name__ == "__main__":
    run_etl()
