import importlib


def test_package_import():
    importlib.import_module("transformer_from_scratch")


def test_quality_gate():
    assert 1 == 2
