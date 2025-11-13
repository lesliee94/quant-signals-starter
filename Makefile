PYTHON ?= python3.11

.PHONY: run test lint format

run:
	streamlit run streamlit_app.py

test:
	pytest

lint:
	ruff check .

format:
	ruff format .
