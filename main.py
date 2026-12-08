from pathlib import Path

ENTRY = (
    "Add a Next Badge progress bar to every profile that advances with each "
    "daily check-in and reveals a one-click mint button when full, turning "
    "every check-in into visible progress and each completed bar into an "
    "immediate badge mint."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
