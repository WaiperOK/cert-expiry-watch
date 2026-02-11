.PHONY: install lint test build all

install:
	python -m pip install -U pip
	python -m pip install -e . ruff build

lint:
	ruff check src tests

test:
	PYTHONPATH=src python -m unittest discover -s tests

build:
	python -m build

all: lint test build
