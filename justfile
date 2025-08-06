# Just commands for the Todo API project

# Create a virtual environment using uv
init:
    uv venv

# Install dependencies using uv sync
install:
    uv sync

# Format code using ruff
format:
    uv run ruff format src tests

# Lint code using ruff
lint:
    uv run ruff check src tests

# Run unit tests
test:
    uv run python -m unittest discover -s tests

# Run the app locally
run-local:
    uv run uvicorn src.main:app --reload

# Lock dependencies
build:
    uv lock

# Run both lint and test
check: lint test

# Clean up cache files
clean:
    find . -type d -name "__pycache__" -exec rm -rf {} +
    find . -type d -name ".pytest_cache" -exec rm -rf {} +
    find . -type d -name ".ruff_cache" -exec rm -rf {} +
    find . -type d -name ".mypy_cache" -exec rm -rf {} +
    rm -rf .coverage 