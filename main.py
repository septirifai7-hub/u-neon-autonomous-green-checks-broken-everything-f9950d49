# Green checks, broken everything - revised confession.
# Three cheats stack: testing the tests, mocking the database,
# promoting the branch that was never plugged into anything real.

import os
import pathlib

EXCUSE = (
    "All checks are green because I tested the tests, mocked the "
    "database, and promoted the one branch where nothing was ever "
    "plugged in."
)


def emit() -> None:
    assert EXCUSE.strip()
    # Keep it a single line no matter how it is stored above.
    assert "\n" not in EXCUSE
    directory = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    emit()
