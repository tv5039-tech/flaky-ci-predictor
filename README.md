# Flaky Test & CI Failure Predictor

A Python project intended to identify inconsistent test outcomes and rank tests by their likelihood of failing after a code change. The goal is to help prioritize CI execution and make evaluation results easier to inspect.

## Project status

Phase 1 provides the package structure and automated foundation tests. Data collection, feature engineering, model training, simulation and the dashboard are planned. No datasets or trained models are included.

## Requirements

- Python 3.12 or newer. Python 3.14 is supported by current releases of the main scientific dependencies according to their PyPI metadata. Dependency versions and platform support can change.
- Windows PowerShell instructions are below.

## Windows setup

From the project folder, create and activate a virtual environment:

~~~powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
~~~

Use py -0p to list installed Python versions. If you have Python 3.12 or 3.13 instead, substitute py -3.12 or py -3.13 in the first command. The virtual environment keeps project packages separate from other Python projects. If activation is unavailable, use .\.venv\Scripts\python.exe in place of python.

## Run tests

~~~powershell
python -m pytest
~~~

The tests check that the packages can be imported and that the project metadata and pytest settings agree.

## Project layout

~~~text
src/
  collect/     CI and test result collection
  features/    Data cleaning and feature preparation
  models/      Model training and evaluation
  simulate/    Historical test prioritization
  dashboard/   Prediction and evaluation visualization
config/        Project configuration
data/          Local data storage
reports/       Evaluation reports
tests/         Automated tests
~~~

## Data and evaluation principles

Future work should use documented, real test outcomes such as JUnit XML reports. Workflow run status alone may not identify individual test results. Keep raw and processed data separate, avoid committing private data, and use chronological evaluation when timestamps are available. Compare future models with simple baselines and report precision, recall, F1 and PR-AUC where appropriate.

## Dependencies

`requirements.txt` lists the planned scientific and application dependencies. The foundation package itself uses the Python standard library. Current compatibility information is available on [PyPI for pandas](https://pypi.org/project/pandas/), [scikit-learn](https://pypi.org/project/scikit-learn/), [XGBoost](https://pypi.org/project/xgboost/) and [SHAP](https://pypi.org/project/shap/). Full dependency installation should be verified on the target machine.
