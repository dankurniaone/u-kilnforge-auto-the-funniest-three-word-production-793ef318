import os
from pathlib import Path


def main() -> None:
    alert = "Pager Resurrected Greg"
    reason = "happily retired since 2019"
    line = f"{alert} ({reason})"

    assert len(alert.split()) == 3, "alert must be exactly three words"
    assert 1 <= len(line) <= 140, "line must fit the 140 character gate"
    assert "\n" not in line, "entry must be one line"
    assert "(" not in alert and ")" not in reason, "keep one parenthetical"
    assert reason.strip(), "reason must not be empty"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
