.PHONY: install test coverage run clean

install:
	pip install -r requirements.txt

test:
	pytest tests/

coverage:
	coverage run -m pytest tests/
	coverage report -m

run:
	python main.py

clean:
	rm -rf __pycache__ .pytest_cache
	rm -rf src/__pycache__ tests/__pycache__ concurrency/__pycache__
	rm -rf data/processed/* results/* plots/* logs/*
