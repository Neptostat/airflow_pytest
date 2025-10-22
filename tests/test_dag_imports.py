from airflow.models import DagBag

def test_dag_import():
    dag_bag = DagBag(dag_folder="dags", include_examples=False)
    assert not dag_bag.import_errors, f"DAG import failures: {dag_bag.import_errors}"
    assert "example_prices_dag" in dag_bag.dags
