"""Tests for the foundation package and its project configuration."""

import importlib
from pathlib import Path
import tomllib

import pytest

import src


@pytest.mark.parametrize(
    "module_name",
    ["src", "src.collect", "src.features", "src.models", "src.simulate", "src.dashboard"],
)
def test_package_imports(module_name: str) -> None:
    """Each planned package should be importable."""
    assert importlib.import_module(module_name).__name__ == module_name


def test_project_configuration() -> None:
    """Package metadata and pytest settings should match the foundation."""
    project_file = Path(__file__).resolve().parents[1] / "pyproject.toml"
    with project_file.open("rb") as file:
        config = tomllib.load(file)

    assert config["project"]["name"] == "flaky-ci-predictor"
    assert config["project"]["version"] == src.__version__
    assert config["project"]["requires-python"] == ">=3.12"
    assert config["tool"]["pytest"]["ini_options"]["testpaths"] == ["tests"]
    assert config["tool"]["setuptools"]["packages"]["find"]["include"] == ["src", "src.*"]
