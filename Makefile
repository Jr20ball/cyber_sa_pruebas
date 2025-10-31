
.PHONY: install format lint test security run

install:
	python -m pip install --upgrade pip
	pip install -e .[dev]

format:
	black src tests
	isort src tests

lint:
	ruff check .

test:
	pytest

security:
	bandit -r src -f json -o bandit-report.json || true
	@command -v semgrep >/dev/null 2>&1 && semgrep scan --config p/ci --json --output semgrep-report.json || echo "Semgrep no instalado (usa: pipx install semgrep)"

run:
	python -m app
