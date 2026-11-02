# Run `just` with no arguments to run the full check.
default: check

install:
    pip install -r requirements-dev.txt

run:
    uvicorn notenest.main:app --reload

lint:
    ruff check .
    ruff format --check .

format:
    ruff check --fix .
    ruff format .

test:
    pytest

check: lint test
