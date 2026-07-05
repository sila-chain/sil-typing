def test_import_and_version():
    import sil_typing

    assert isinstance(sil_typing.__version__, str)
