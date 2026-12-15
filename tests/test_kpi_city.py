import sqlite3

import pandas as pd

import kpi


def _seed_database(path):
    with sqlite3.connect(path) as connection:
        pd.DataFrame(
            [
                {"city": "Mumbai", "kpi": "population", "value": 12442373, "period": 2021},
                {"city": "Delhi", "kpi": "population", "value": 16787941, "period": 2021},
            ]
        ).to_sql("city_kpi", connection, index=False)


def test_city_kpi_returns_requested_city(monkeypatch, tmp_path):
    database = tmp_path / "test.db"
    _seed_database(database)
    monkeypatch.setattr(kpi, "DATABASE", database)

    result = kpi.city_kpi("Mumbai")

    assert result["city"].tolist() == ["Mumbai"]
    assert result["value"].tolist() == [12442373]


def test_city_kpi_treats_injection_attempt_as_city_name(monkeypatch, tmp_path):
    database = tmp_path / "test.db"
    _seed_database(database)
    monkeypatch.setattr(kpi, "DATABASE", database)

    result = kpi.city_kpi("Mumbai' OR 1=1 --")

    assert result.empty
