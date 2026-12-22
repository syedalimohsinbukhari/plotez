"""Tests for the warning about the Python version that is about to lose support."""

import importlib
import sys
import warnings

import pytest

import plotez


def test_python_310_warns_on_import(monkeypatch):
    """Importing plotez on Python 3.10 says when support ends."""
    monkeypatch.setattr(sys, "version_info", (3, 10, 12, "final", 0))
    with pytest.warns(FutureWarning, match="last release series to support Python 3.10"):
        importlib.reload(plotez)


def test_newer_python_does_not_warn(monkeypatch):
    """Importing plotez on Python 3.11 or later is silent."""
    monkeypatch.setattr(sys, "version_info", (3, 11, 0, "final", 0))
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        importlib.reload(plotez)
