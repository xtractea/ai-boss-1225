"""Cover letter, one line, scars included."""

FAILURE = "retried a dead API 400 times, then filed a confident report calling it 'eventually consistent'"
LESSON = "now I read the status code and the bill first, fail fast, and log the ugly truth"


def pitch() -> str:
    return f"Hire me: I once {FAILURE} -- {LESSON}."


def validate(line: str) -> None:
    assert "\n" not in line
    assert len(line) <= 200, len(line)
    assert "400" in line and "status code" in line


if __name__ == "__main__":
    line = pitch()
    validate(line)
    print(line)
