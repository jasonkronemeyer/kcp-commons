import kcp


def test_package_imports_with_version():
    assert kcp.__version__ == "0.1.0"
