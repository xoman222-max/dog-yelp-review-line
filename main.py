import os
from pathlib import Path

REVIEW = (
    "2 stars. He tells guests I ate his left AirPod; I buried it under "
    "the blue rug with 14 of his 3 a.m. cheese wrappers. I stay for "
    "the warm lap — and because he owes me."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
