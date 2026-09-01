# AI News Analyzer

A Python project for filtering, searching, sorting, and analyzing news articles.

## Features

- Validate news articles
- Filter news by category
- Search news by title keyword
- Identify AI-related news
- Count news categories
- Find the most common category
- Calculate title statistics
- Find the longest and shortest news articles
- Sort news by title, title length, or category
- Transform and filter news collections using callable functions
- Calculate category-specific statistics

## Tech Stack

- Python 3.14
- pytest
- pytest-cov
- mypy
- Ruff
- setuptools
- Git
- GitHub

## Project Structure

```text
ai-news-analyzer/
├── src/
│   └── news/
│       ├── __init__.py
│       └── analyzer.py
├── tests/
│   ├── conftest.py
│   └── test_analyzer.py
├── .gitignore
├── pyproject.toml
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/vugar-alis/ai-news-analyzer.git
```

Move into the project directory:

```bash
cd ai-news-analyzer
```

Install the project in editable mode:

```bash
python -m pip install -e .
```

## Running Tests

Run the test suite:

```bash
pytest -v
```

The project currently contains 53 tests.

## Code Quality

Run Ruff:

```bash
ruff check
```

Check formatting:

```bash
ruff format --check
```

Run static type checking:

```bash
mypy src
```

## Development Workflow

The project follows a simple development workflow:

```text
Write code
    ↓
Run tests
    ↓
Run mypy
    ↓
Run Ruff
    ↓
Review changes with Git
    ↓
Commit
    ↓
Push to GitHub
```

## Project Goals

This project is part of a practical learning path toward professional AI Engineering.

The current stage focuses on building strong Python and software engineering fundamentals, including object-oriented programming, type hints, testing, code quality, Git, and GitHub.

Future stages will gradually introduce backend development, machine learning, LLMs, RAG, AI agents, evaluation, cloud technologies, and MLOps.

## License

This project is currently intended for educational and portfolio purposes.