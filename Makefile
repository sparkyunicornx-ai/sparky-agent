PY?=python

.PHONY: install build-index run test

install:
	$(PY) -m pip install -U pip
	$(PY) -m pip install -e ".[all]"

build-index:
	$(PY) -m sparky_agent.cli build-index --corpus ./corpus --out ./data

run:
	uvicorn sparky_agent.api.app:app --host 0.0.0.0 --port 8080

test:
	$(PY) -m pytest -q
