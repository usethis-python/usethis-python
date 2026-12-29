"""pytest directory and configuration setup."""

from __future__ import annotations

import shutil

from usethis._config import usethis_config
from usethis._console import instruct_print, tick_print
from usethis._integrations.project.layout import get_tests_dir_str

_EXAMPLE_TEST_CONTENT = '''\
def test_add():
    """An example test - replace with your own tests!"""
    assert 1 + 1 == 2
'''


def add_pytest_dir() -> None:
    """Create the tests directory and conftest.py if they do not already exist."""
    tests_dir_name = get_tests_dir_str()
    tests_dir = usethis_config.cpd() / tests_dir_name

    if not tests_dir.exists():
        tick_print(f"Creating '/{tests_dir_name}'.")
        tests_dir.mkdir()

    if (tests_dir / "conftest.py").exists():
        # Early exit; conftest.py already exists
        return

    tick_print(f"Writing '/{tests_dir_name}/conftest.py'.")
    (tests_dir / "conftest.py").write_text(
        "collect_ignore_glob = []\npytest_plugins = []\n", encoding="utf-8"
    )


def add_example_test() -> None:
    """Create an example test file in the tests directory if it does not already exist."""
    tests_dir_name = get_tests_dir_str()
    tests_dir = usethis_config.cpd() / tests_dir_name

    if (tests_dir / "test_example.py").exists():
        # Early exit; example test already exists
        return

    # Use pytest's default test-file patterns without importing project tests.
    if any(
        path.is_file()
        for pattern in ("test_*.py", "*_test.py")
        for path in tests_dir.rglob(pattern)
    ):
        return

    tick_print(f"Writing '/{tests_dir_name}/test_example.py'.")
    (tests_dir / "test_example.py").write_text(_EXAMPLE_TEST_CONTENT, encoding="utf-8")


def remove_pytest_dir() -> None:
    """Remove the tests directory if it contains only managed files."""
    tests_dir_name = get_tests_dir_str()
    tests_dir = usethis_config.cpd() / tests_dir_name

    if not tests_dir.exists():
        # Early exit; tests directory does not exist
        return

    managed_files = {tests_dir / "conftest.py", tests_dir / "test_example.py"}
    if set(tests_dir.iterdir()) <= managed_files:
        # The only files in the directory are managed files
        tick_print(f"Removing '/{tests_dir_name}'.")
        shutil.rmtree(tests_dir)
    else:
        instruct_print(
            f"Reconfigure the '/{tests_dir_name}' directory to run without pytest."
        )
        # Note we don't actually remove the directory, just explain what needs to be done.
