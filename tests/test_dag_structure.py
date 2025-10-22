from airflow.models import DagBag

def get_dag():
    bag = DagBag(dag_folder="dags", include_examples=False)
    return bag.dags["example_prices_dag"]

def test_schedule_and_params():
    dag = get_dag()
    assert dag.schedule == "@daily"
    assert "raw_prices" in dag.params

def test_task_ids():
    dag = get_dag()
    assert {"clean", "average"} == set(t.task_id for t in dag.tasks)
