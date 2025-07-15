# My Python Project

A modern Python project template using `uv` as the package manager.

## Features

- 🚀 Modern Python project structure
- 📦 Package management with `uv`
- 🧪 Testing with `pytest`
- 🔧 Code formatting with `black`
- 📋 Import sorting with `isort`
- 🔍 Linting with `ruff`
- 🏷️ Type checking with `mypy`
- 📁 Organized project structure

## Project Structure

```
my-python-project/
├── src/
│   └── my_python_project/
│       ├── __init__.py
│       └── core.py
├── tests/
│   ├── __init__.py
│   └── test_core.py
├── .github/
│   └── copilot-instructions.md
├── .gitignore
├── .python-version
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11+
- `uv` (install from https://github.com/astral-sh/uv)

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd my-python-project
```

2. Install dependencies:
```bash
uv sync
```

3. Install the package in development mode:
```bash
uv pip install -e .
```

## Usage

### Running the Application

```bash
# Run the main application
uv run python main.py

# Or use the installed command
uv run my-python-project
```

### Development

#### Running Tests

```bash
# Run all tests
uv run pytest

# Run tests with coverage
uv run pytest --cov=my_python_project

# Run tests in watch mode
uv run pytest --watch
```

#### Code Quality

```bash
# Format code
uv run black .

# Sort imports
uv run isort .

# Lint code
uv run ruff check .

# Type check
uv run mypy .

# Run all quality checks
uv run black . && uv run isort . && uv run ruff check . && uv run mypy .
```

#### Adding Dependencies

```bash
# Add a runtime dependency
uv add requests

# Add a development dependency
uv add --dev pytest-cov

# Remove a dependency
uv remove requests
```

## Package Management with uv

This project uses `uv` for fast, reliable Python package management:

- **Fast**: uv is 10-100x faster than pip
- **Reliable**: Deterministic dependency resolution
- **Modern**: Built for modern Python development

### Key uv Commands

- `uv init`: Initialize a new project
- `uv add <package>`: Add a dependency
- `uv remove <package>`: Remove a dependency
- `uv sync`: Install dependencies from lockfile
- `uv run <command>`: Run a command in the project environment
- `uv pip install -e .`: Install package in development mode

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and quality checks
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.