import importlib


def test_package_import():
    importlib.import_module("transformer_from_scratch")


def test_deliberate_failure():
    assert 1 == 2
