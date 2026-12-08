from pathlib import Path

ENTRY = (
    "Add a Next Badge progress bar to every profile that fills with each "
    "daily check-in and reveals a one-click mint button when full, giving "
    "users a visible reason to check in and mint right away."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
