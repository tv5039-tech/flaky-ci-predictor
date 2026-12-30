# Project: Flaky Test & CI Failure Predictor

## Project Goal
Build a machine learning tool that:
1. Identifies flaky tests (tests that produce inconsistent pass/fail results).
2. Predicts which tests are most likely to fail after a code change.
3. Ranks tests by failure risk to help prioritize CI execution.
4. Provides a dashboard to visualize predictions and evaluation results.

## Instructions for Codex
- Read this file before making changes.
- Explain technical concepts in beginner-friendly language.
- Work in small, logical steps.
- Before coding, explain the implementation plan.
- Do not modify unrelated files.
- Do not invent datasets, experimental results, or model performance.
- Never expose API keys, tokens, or passwords.

## Technology Stack
- Python
- pandas
- scikit-learn
- XGBoost
- SHAP
- Streamlit
- GitHub API
- pytest

## Project Structure
- `src/collect/`: Collect CI and test result data.
- `src/features/`: Clean data and create model features.
- `src/models/`: Train and evaluate ML models.
- `src/simulate/`: Simulate historical CI test prioritization.
- `src/dashboard/`: Build the Streamlit dashboard.
- `config/`: Store configuration.
- `tests/`: Store automated tests.
- `reports/`: Store evaluation reports.

## Machine Learning Rules
- Use chronological train/test splits wherever data has a time dimension.
- Never allow future information to leak into training features.
- Compare ML models against simple baselines.
- Report precision, recall, F1-score and PR-AUC where appropriate.
- Do not report accuracy alone.
- Use fixed random seeds for reproducibility.
- Clearly explain limitations and assumptions.

## Data Rules
- Never fabricate real-world CI results.
- Keep raw and processed datasets separate.
- Do not commit private data, credentials, or large datasets.
- GitHub workflow history alone may not contain individual test outcomes. Check for test reports such as JUnit XML before designing the data pipeline.

## Code Quality
- Use clear variable and function names.
- Include type hints and useful docstrings.
- Write tests for important functionality.
- Keep modules focused and maintainable.
- Explain important implementation decisions.