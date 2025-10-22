# Airflow + pytest Starter

A tiny, test-first Airflow project you can start committing to right away. It includes:

- A sample DAG (`example_prices_dag.py`) with small, pure-Python task logic
- Pytest tests for DAG import/structure and unit tests for task functions
- CI configs (GitHub Actions + Azure Pipelines)
- Makefile and basic project scaffolding

## Quick start (local, no Docker)

1. Create a virtual env and install deps:
   ```bash
   python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

2. Run tests:
   ```bash
   make test
   # or
   pytest -q
   ```

3. (Optional) Run the DAG in an Airflow instance later with Docker (see `dev/docker-compose.yaml`).

## Project layout

```
.
├─ dags/
│  └─ example_prices_dag.py
├─ src/
│  └─ price_lib.py
├─ tests/
│  ├─ test_dag_imports.py
│  ├─ test_dag_structure.py
│  └─ test_task_logic.py
├─ dev/
│  └─ docker-compose.yaml
├─ .github/workflows/ci.yml
├─ azure-pipelines.yml
├─ Makefile
├─ pytest.ini
├─ requirements.txt
└─ README.md
```

## Commit roadmap (human-like, small steps)

1. chore: bootstrap repo with README and gitignore  
2. feat: add minimal requirements and pytest config  
3. feat(dags): add example_prices_dag with daily schedule  
4. feat(src): add pure Python price functions (no Airflow deps)  
5. test: add DAG import test using DagBag  
6. test: add DAG structure test (task ids, schedule, params)  
7. test: add unit tests for price functions (edge cases)  
8. ci(github): add basic pytest workflow  
9. ci(azure): add azure-pipelines config for pytest  
10. chore: add Makefile for test/lint targets  
11. docs: update README with run instructions  
12. feat: add simple retry + timeout configs to tasks  
13. chore: (optional) add dev/docker-compose to run Airflow locally  
14. test: add e2e-style smoke test placeholder (marked xfail)  
15. refactor: split DAG business logic into src module

Commit these one by one over a few days as you enhance tests and docs.

## Notes

- We keep business logic in `src/price_lib.py` so it’s easy to unit test without Airflow.
- Airflow-specific operators call those pure functions and only handle xcoms/serialisation.
- Keep DAGs tiny; keep logic in `src/`.
