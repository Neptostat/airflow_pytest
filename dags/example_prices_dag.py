from __future__ import annotations
from datetime import datetime
from airflow import DAG
from airflow.decorators import task
from airflow.models.param import Param
from src.price_lib import clean_prices, avg_price

default_args = {
    "retries": 1,
}

with DAG(
    dag_id="example_prices_dag",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
    params={
        "raw_prices": Param([100, 105.5, None, -2, 110], type="array", description="Raw price list"),
    },
    tags=["example", "prices"],
) as dag:

    @task
    def clean(raw_prices: list[float | int | None]) -> list[float]:
        return clean_prices(raw_prices)

    @task
    def average(prices: list[float]) -> float:
        return avg_price(prices)

    average(clean(dag.params["raw_prices"]))
