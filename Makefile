.PHONY: venv install build smoke clean all

PY := .venv/bin/python
PIP := .venv/bin/pip

venv:
	python3 -m venv .venv

install: venv
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

build:
	$(PY) builders/build_all.py

smoke:
	$(PY) builders/smoke_test.py

lab:
	.venv/bin/jupyter lab

clean:
	rm -rf data/*.zip data/*.csv

all: install build smoke
