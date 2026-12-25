
from pathlib import Path
import subprocess

root = Path(
    subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"],
        text=True
    ).strip()
)

directories = [
    "data/raw",
    "data/processed",
    "research/reference",
    "research/momentum-accumulation",
    "research/swing-trading",
    "src/data",
    "src/backtesting",
    "src/strategies",
    "src/portfolio",
    "src/analytics",
    "tests",
    "configs",
    "scripts",
    "results/reports",
    "results/artifacts",
    "docs",
    "notebooks",
]

for directory in directories:
    path = root / directory
    path.mkdir(parents=True, exist_ok=True)
    (path / ".gitkeep").touch(exist_ok=True)

gitignore = """
# Quant Trading Lab
.venv/
__pycache__/
*.pyc
.pytest_cache/
.ipynb_checkpoints/
.ruff_cache/

# Credentials
.env
.env.*
!.env.example

# Large datasets
/data/raw/*
!/data/raw/.gitkeep
/data/processed/*
!/data/processed/.gitkeep

# Historical research archives
/research/reference/*
!/research/reference/.gitkeep

# Generated artifacts
/results/artifacts/*
!/results/artifacts/.gitkeep
"""

agents = """# Quant Trading Lab — Agent Instructions

## Objective
Discover robust, systematic trading strategies.
Finding no profitable strategy is an acceptable result.

## Rules
- Never modify raw datasets.
- Never commit large datasets or credentials.
- Prevent look-ahead and survivorship bias.
- Use point-in-time index membership.
- Execute trades only after signal generation.
- Include realistic transaction costs and slippage.
- Keep holdout periods isolated from optimization.
- Do not silently discard unfavorable results.
- Prefer reproducible research over maximum returns.
- Do not execute live trades or deploy capital.

## Development
- Use Python.
- Write modular, testable code.
- Record experiment configurations and random seeds.
- Add correctness tests for all backtesting logic.
- Save research reports under results/reports/.
- Save generated trade logs under results/artifacts/.
- Document assumptions, limitations and failed experiments.

## Workflow
1. Audit available datasets.
2. Establish the experimental protocol.
3. Build and test the backtesting engine.
4. Implement baseline strategies.
5. Research candidate strategies.
6. Validate results and document findings.
"""

requirements = """numpy
pandas
polars
pyarrow
duckdb
scipy
statsmodels
scikit-learn
matplotlib
plotly
pytest
ruff
ipykernel
"""


def create_if_missing(filename, content):
    path = root / filename
    if not path.exists():
        path.write_text(content, encoding="utf-8")
        print(f"Created: {filename}")
    else:
        print(f"Preserved: {filename}")


ignore_path = root / ".gitignore"

existing = (
    ignore_path.read_text(encoding="utf-8-sig")
    if ignore_path.exists()
    else ""
)

if "# Quant Trading Lab" not in existing:
    with ignore_path.open("a", encoding="utf-8") as file:
        file.write("\n" + gitignore)

create_if_missing("AGENTS.md", agents)
create_if_missing("requirements.in", requirements)
create_if_missing("README.md", "# Quant Trading Lab\n")

print(f"\nRepository initialized: {root}")
