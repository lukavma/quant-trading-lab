# Quant Trading Lab — Agent Instructions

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
