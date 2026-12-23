import pytest

from project_name import paths

FOLDERS = ["RAW_DATA", "INTERMEDIATE_DATA", "PROCESSED_DATA", "MODELS", "MODEL_OUTPUT", "REPORTING"]


@pytest.mark.parametrize("name", FOLDERS)
def test_data_folders_exist(name):
    assert getattr(paths, name).is_dir()
