# FastAPI Todo API

A beginner-friendly FastAPI project for managing todo items. This project demonstrates how to build a clean, modern Python API using FastAPI, Pydantic, and modern Python tooling.

## Features

- ✅ CRUD-L API for managing Todo items
- ✅ JSON file-based persistence
- ✅ Pydantic models for data validation
- ✅ Swagger/OpenAPI documentation
- ✅ Health check endpoint
- ✅ Request/response logging
- ✅ Unit tests
- ✅ Modern Python tooling with uv and ruff

## Requirements

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer and resolver
- [just](https://github.com/casey/just) - Command runner (optional but recommended)

## Project Structure

```
.
├── .github/workflows    # GitHub Actions workflows
├── src/                 # Source code
│   ├── api/             # API endpoints
│   ├── models/          # Pydantic models
│   └── utils/           # Utility modules
├── tests/               # Unit tests
├── .gitignore           # Git ignore file
├── justfile             # Just commands
├── pyproject.toml       # Project configuration
└── README.md            # Project documentation
```

## Getting Started

### Installation

1. Clone this repository
2. Install uv and just if you haven't already
3. Run the following commands:

```bash
# Create a virtual environment
just init

# Install dependencies
just install
```

### Running the API

```bash
# Run the API locally
just run-local
```

The API will be available at http://localhost:8000.

API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Available Commands

- `just init` - Create a virtual environment
- `just install` - Install dependencies
- `just format` - Format code with ruff
- `just lint` - Lint code with ruff
- `just test` - Run unit tests
- `just run-local` - Run the API locally
- `just build` - Lock dependencies
- `just check` - Run both lint and test
- `just clean` - Clean up cache files

## API Endpoints

- `GET /healthz` - Health check endpoint
- `GET /todos` - Get all todos
- `GET /todos/{todo_id}` - Get a specific todo
- `POST /todos` - Create a new todo
- `PUT /todos/{todo_id}` - Update a todo
- `DELETE /todos/{todo_id}` - Delete a todo

## License

This project is licensed under the MIT License.
