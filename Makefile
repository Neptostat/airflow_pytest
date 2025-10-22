.PHONY: test lint fmt

test:
	pytest -q

lint:
	python -m pyflakes dags src tests || true

fmt:
	python -m isort . || true
	python -m black . || true
