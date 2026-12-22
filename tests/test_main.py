import pytest
from main import check_version_python

@pytest.mark.parametrize("current_version, expected", [((3, 10), True), ((3, 9), False), ((3, 11), True)])

def test_check_version_python(current_version, expected):
    assert check_version_python(current_version) == expected